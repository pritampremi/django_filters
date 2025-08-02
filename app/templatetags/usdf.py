from django import template

register=template.Library()

@register.filter('swap')
def swapping(value):
    return value.swapcase()

@register.filter()
def remove(value,ss):
    return value.replace(ss,'')


#register.filter('swap',swapping)
#register.filter('remove',remove)