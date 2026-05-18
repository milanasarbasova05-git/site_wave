import json
import requests
import uuid
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpResponseNotFound, Http404, HttpResponseRedirect, \
    HttpResponsePermanentRedirect, JsonResponse
from django.urls import reverse
from django.template.defaultfilters import slugify
from django.contrib.auth.decorators import login_required, permission_required
from django.views.decorators.csrf import csrf_exempt
from django.core.exceptions import PermissionDenied
from .models import Tariff, Category, Tag, UploadFile
from .forms import AddTariffForm, UploadFileForm

menu = [
    {'title': 'Главная', 'url_name': 'home'},
    {'title': 'О сайте', 'url_name': 'about'},
    {'title': 'Контакты', 'url_name': 'contact'},
]



def index(request):
    tariffs = Tariff.objects.filter(is_available=True)
    data = {
        'title': 'Главная страница',
        'menu': menu,
        'tariffs': tariffs,
        'cat_selected': 0,
    }
    return render(request, 'main/index.html', data)


def about(request):
    if request.method == 'POST':
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            upload = UploadFile(file=form.cleaned_data['file'])
            upload.save()
            return HttpResponse('Файл успешно загружен')
    else:
        form = UploadFileForm()
    return render(request, 'main/about.html', {
        'title': 'О сайте',
        'menu': menu,
        'form': form
    })


def contact(request):
    return render(request, 'main/contact.html', {'title': 'Контакты', 'menu': menu})


def login(request):
    return HttpResponse("Вход в личный кабинет")


def tariffs(request, tariff_id):
    return HttpResponse(f"<h1>Тариф</h1><p>ID: {tariff_id}</p>")


def tariffs_by_slug(request, tariff_slug):
    if request.GET:
        print(request.GET)
    return HttpResponse(f"<h1>Тариф</h1><p>Slug: {tariff_slug}</p>")


def show_tariff_detail(request, tariff_slug):
    tariff = get_object_or_404(Tariff, slug=tariff_slug)
    return render(request, 'main/tariff_detail.html', {
        'tariff': tariff,
        'title': tariff.title,
        'menu': menu,
    })


@login_required
def add_tariff(request):
    if not request.user.is_superuser:
        raise PermissionDenied("У вас нет прав для добавления тарифов")

    if request.method == 'POST':
        form = AddTariffForm(request.POST, request.FILES)
        if form.is_valid():
            tariff = form.save(commit=False)
            tariff.author = request.user
            tariff.save()
            form.save_m2m()
            return redirect('home')
    else:
        form = AddTariffForm()
    return render(request, 'main/add_tariff.html', {
        'menu': menu,
        'title': 'Добавление тарифа',
        'form': form
    })

def show_category(request, cat_slug):
    category = get_object_or_404(Category, slug=cat_slug)
    tariffs = Tariff.objects.filter(cat=category, is_available=True)
    data = {
        'title': f'Категория: {category.name}',
        'menu': menu,
        'tariffs': tariffs,
        'cat_selected': category.id,
    }
    return render(request, 'main/index.html', data)


def show_tag_tariffs(request, tag_slug):
    tag = get_object_or_404(Tag, slug=tag_slug)
    tariffs = tag.tariffs.filter(is_available=True)
    data = {
        'title': f'Тег: {tag.name}',
        'menu': menu,
        'tariffs': tariffs,
        'cat_selected': None,
    }
    return render(request, 'main/index.html', data)


def archive(request, year):
    if year > 2023:
        return redirect('home')
    return HttpResponse(f"<h1>Архив по годам</h1><p>{year}</p>")


def redirect_to_premium(request):
    url = reverse('tariff_slug', args=('premium',))
    return HttpResponsePermanentRedirect(url)


def redirect_to_minimum(request):
    url = reverse('tariff_slug', args=('minimum',))
    return HttpResponsePermanentRedirect(url)

def handle_uploaded_file(f):
    name = f.name
    ext = ''
    if '.' in name:
        ext = name[name.rindex('.'):]
        name = name[:name.rindex('.')]
    suffix = str(uuid.uuid4())
    with open(f"uploads/{name}_{suffix}{ext}", "wb+") as destination:
        for chunk in f.chunks():
            destination.write(chunk)

def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Страница не найдена</h1>")


def handler403(request, exception):
    return render(request, '403.html', status=403)

def gpt_page(request):
    return render(request, 'main/gpt.html', {'title': 'Чат с YandexGPT'})


@csrf_exempt
def ask_gpt(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            prompt = data.get('prompt', '')

            API_KEY = 'AQVN1jsgdc3mOV5VGog3M7rCH1FQtc-iELl-x0TD'
            FOLDER_ID = 'b1g6uo66597neqafl96m'

            url = 'https://llm.api.cloud.yandex.net/foundationModels/v1/completion'
            headers = {
                'Authorization': f'Api-Key {API_KEY}',
                'Content-Type': 'application/json'
            }

            payload = {
                "modelUri": f"gpt://{FOLDER_ID}/yandexgpt-lite",
                "completionOptions": {
                    "stream": False,
                    "temperature": 0.6,
                    "maxTokens": 200
                },
                "messages": [
                    {
                        "role": "user",
                        "text": prompt
                    }
                ]
            }

            response = requests.post(url, headers=headers, json=payload)
            result = response.json()

            if 'result' in result:
                answer = result['result']['alternatives'][0]['message']['text']
                return JsonResponse({'answer': answer, 'success': True})
            else:
                return JsonResponse({'error': str(result), 'success': False})

        except Exception as e:
            return JsonResponse({'error': str(e), 'success': False})

    return JsonResponse({'error': 'Метод не поддерживается', 'success': False})