from django import template
import main.views as views
from main.models import Category, Tag

register = template.Library()

@register.simple_tag()
def get_categories():
    return views.categories_db
@register.inclusion_tag('main/includes/categories.html')
def show_categories(cat_selected=0):
    cats = Category.objects.all()
    return {'cats': cats, 'cat_selected': cat_selected}
@register.inclusion_tag('main/includes/tags.html')
def show_all_tags():
    return {'tags': Tag.objects.all()}