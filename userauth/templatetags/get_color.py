from django import template 

register = template.Library() 

@register.simple_tag
def color(value):
    color_dict = {
        'error': 'bg-rose-500',
        'success': 'bg-green-500',
    }
    return color_dict[value]
