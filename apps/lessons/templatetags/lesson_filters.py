from django import template
from django.utils import translation

register = template.Library()

FALLBACK_LANGS = ('uk', 'ru', 'en', 'fr')


@register.filter
def split(value, arg):
    """Split a string by the given separator."""
    return value.split(arg)


@register.filter
def get_emoji(value):
    """Get the first word (emoji) from the title."""
    if not value:
        return ''
    parts = value.split(' ', 1)
    return parts[0] if parts else ''


@register.filter
def get_text_after_emoji(value):
    """Get the text after the first word (emoji)."""
    if not value:
        return ''
    parts = value.split(' ', 1)
    return parts[1] if len(parts) > 1 else ''


@register.filter
def localized(obj, field_name):
    """
    Return the value of `field_name` for the currently active language,
    falling back cleanly across ('uk', 'ru', 'en', 'fr') and base `field_name`.
    """
    if obj is None or not field_name:
        return ''
    active_lang = (translation.get_language() or 'uk').split('-')[0].lower()
    lang_order = [active_lang] + [l for l in FALLBACK_LANGS if l != active_lang]
    for lang in lang_order:
        val = getattr(obj, f"{field_name}_{lang}", None)
        if val:
            return val
    return getattr(obj, field_name, '') or ''
