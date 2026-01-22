from django import template

register = template.Library()

@register.filter
def dict_has_key(dict_obj, key):
    return key in dict_obj
