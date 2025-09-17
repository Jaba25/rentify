from django import template
from django.utils.translation import gettext

register = template.Library()

@register.filter
def translate_category(category_name):
    """Translate category names using Django's translation system"""
    return gettext(category_name)