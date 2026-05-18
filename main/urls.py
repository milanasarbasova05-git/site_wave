from django.urls import path, re_path, register_converter
from main import views, converters

register_converter(converters.FourDigitYearConverter, 'year4')

urlpatterns = [
    path('', views.index, name = 'home'),
    path('about/', views.about, name='about'),
    path('tariffs/<int:tariff_id>/', views.tariffs, name = 'tariff_id'),
    path('tariffs/<slug:tariff_slug>/', views.tariffs_by_slug, name = 'tariff_slug'),
    path('archive/<year4:year>/', views.archive, name = 'archive'),
    path('premium/', views.redirect_to_premium, name='premium'),
    path('minimum/', views.redirect_to_minimum, name='minimum'),
    path('tariff/<slug:tariff_slug>/', views.show_tariff_detail, name='tariff_detail'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login, name='login'),
    path('category/<slug:cat_slug>/', views.show_category, name='category'),
    path('tag/<slug:tag_slug>/', views.show_tag_tariffs, name='tag'),
    path('add-tariff/', views.add_tariff, name='add_tariff'),
    path('gpt/', views.gpt_page, name='gpt'),
    path('ask-gpt/', views.ask_gpt, name='ask_gpt'),
]
