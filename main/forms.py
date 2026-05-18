from django import forms
from .models import Tariff, Category, Tag
from django.core.exceptions import ValidationError


class AddTariffForm(forms.ModelForm):
    class Meta:
        model = Tariff
        fields = ['title', 'photo', 'slug', 'description', 'price', 'speed', 'gb', 'minutes', 'is_available', 'cat', 'tags']
        labels = {
            'title': 'Название',
            'slug': 'URL',
            'description': 'Описание',
            'price': 'Цена',
            'speed': 'Скорость',
            'gb': 'Гигабайты',
            'minutes': 'Минуты',
            'is_available': 'Доступен',
            'cat': 'Категория',
            'tags': 'Теги',
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input'}),
            'slug': forms.TextInput(attrs={'class': 'form-input'}),
            'description': forms.Textarea(attrs={'cols': 50, 'rows': 5, 'class': 'form-textarea'}),
            'price': forms.NumberInput(attrs={'class': 'form-input'}),
            'speed': forms.TextInput(attrs={'class': 'form-input'}),
            'gb': forms.NumberInput(attrs={'class': 'form-input'}),
            'minutes': forms.NumberInput(attrs={'class': 'form-input'}),
            'cat': forms.Select(attrs={'class': 'form-select'}),
        }

    cat = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        label='Категория',
        empty_label='Выберите категорию',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all(),
        label='Теги',
        required=False,
        widget=forms.CheckboxSelectMultiple
    )

    def clean_title(self):
        title = self.cleaned_data['title']
        if len(title) > 50:
            raise ValidationError('Длина названия превышает 50 символов')
        if title and title[0].islower():
            raise ValidationError('Название должно начинаться с заглавной буквы')
        return title

class UploadFileForm(forms.Form):
    file = forms.FileField(label='Выберите файл')