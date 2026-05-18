menu = [
    {'title': 'О сайте', 'url_name': 'about'},
    {'title': 'Обратная связь', 'url_name': 'contact'},
]

def get_wave_context(request):
    return {'mainmenu': menu}

