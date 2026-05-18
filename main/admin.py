from django.contrib import admin
from .models import Tariff, Category
from django.contrib import messages
from django.utils.html import mark_safe

class PriceFilter(admin.SimpleListFilter):
    title = 'Цена'
    parameter_name = 'price'

    def lookups(self, request, model_admin):
        return [
            ('cheap', 'Дешевые (до 500 руб.)'),
            ('medium', 'Средние (500-1000 руб.)'),
            ('expensive', 'Дорогие (от 1000 руб.)'),
        ]

    def queryset(self, request, queryset):
        if self.value() == 'cheap':
            return queryset.filter(price__lt=500)
        if self.value() == 'medium':
            return queryset.filter(price__gte=500, price__lte=1000)
        if self.value() == 'expensive':
            return queryset.filter(price__gt=1000)
        return queryset

@admin.register(Tariff)
class TariffAdmin(admin.ModelAdmin):
    fields = ['title', 'slug', 'description', 'price', 'speed', 'gb', 'minutes', 'photo', 'cat', 'tags', 'is_available']
    list_display = ('id', 'title', 'photo_preview', 'price', 'is_available', 'time_create', 'brief_info')
    list_display_links = ('id', 'title')
    ordering = ['-time_create', 'title']
    list_per_page = 5
    list_editable = ('is_available',)
    search_fields = ['title', 'cat__name']
    list_filter = ['cat__name', 'is_available', PriceFilter]
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']
    save_on_top = True
    readonly_fields = ['photo_preview']

    @admin.display(description="Краткое описание")
    def brief_info(self, tariff: Tariff):
        return f"Описание: {len(tariff.description)} символов"

    @admin.display(description="Фото")
    def photo_preview(self, tariff: Tariff):
        if tariff.photo:
            return mark_safe(f'<img src="{tariff.photo.url}" width="30" height="30">')
        return "Нет фото"

    @admin.action(description="Опубликовать выбранные тарифы")
    def set_available(self, request, queryset):
        count = queryset.update(is_available=True)
        self.message_user(request, f"Активировано {count} тарифов.")

    @admin.action(description="Снять с публикации выбранные тарифы")
    def set_not_available(self, request, queryset):
        count = queryset.update(is_available=False)
        self.message_user(request, f"Деактивировано {count} тарифов.", messages.WARNING)

    actions = [set_available, set_not_available]

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_display_links = ('id', 'name')