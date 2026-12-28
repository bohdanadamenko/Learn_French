import re
from django.conf import settings
from django.contrib.auth import middleware as auth_mw
from django.contrib.auth.models import AnonymousUser
from django.db import DatabaseError
from django.utils import translation
from django.utils.functional import SimpleLazyObject

SUPPORTED_LANGS = {code for code, _ in getattr(settings, 'LANGUAGES', [('uk', 'Ukrainian')])}
LANG_PREFIX_RE = re.compile(r'^/(uk|ru|en|fr)(?:/|$)')


def _safe_get_user(request):
    try:
        return auth_mw.get_user(request)
    except DatabaseError:
        return AnonymousUser()


class SafeAuthenticationMiddleware(auth_mw.AuthenticationMiddleware):
    """Degrades gracefully to AnonymousUser if the database is temporarily unavailable."""
    def process_request(self, request):
        request.user = SimpleLazyObject(lambda: _safe_get_user(request))


class DefaultLanguageMiddleware:
    """
    Resolves language in priority order:
    1. Explicit URL prefix (/<lang>/...) or ?lang=<lang> query parameter.
    2. User's saved language cookie or session.
    3. Universal /sections/<slug>/ auto-detection from Accept-Language if supported.
    4. Platform default 'uk'.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        chosen_lang = None
        persist_cookie = False

        # 1. Explicit URL path prefix: /uk/..., /ru/..., /en/..., /fr/...
        m = LANG_PREFIX_RE.match(request.path_info or '')
        if m and m.group(1) in SUPPORTED_LANGS:
            chosen_lang = m.group(1)
            persist_cookie = True

        # 2. Explicit query param: ?lang=fr
        query_lang = (request.GET.get('lang') or '').strip().lower()
        if not chosen_lang and query_lang in SUPPORTED_LANGS:
            chosen_lang = query_lang
            persist_cookie = True

        # 3. Existing cookie or session
        if not chosen_lang:
            language_cookie = request.COOKIES.get(settings.LANGUAGE_COOKIE_NAME)
            session_language = (
                request.session.get('django_language')
                if hasattr(request, 'session')
                else None
            )
            if language_cookie in SUPPORTED_LANGS:
                chosen_lang = language_cookie
            elif session_language in SUPPORTED_LANGS:
                chosen_lang = session_language

        # 4. Auto-language link (/sections/<slug>/) without prior cookie -> check Accept-Language
        if not chosen_lang and (request.path_info or '').startswith('/sections/'):
            accept = (request.META.get('HTTP_ACCEPT_LANGUAGE') or '').lower()
            for part in accept.split(','):
                tag = part.split(';')[0].strip().split('-')[0]
                if tag in SUPPORTED_LANGS:
                    chosen_lang = tag
                    break

        # 5. Fallback default: 'uk'
        if not chosen_lang:
            chosen_lang = 'uk'

        translation.activate(chosen_lang)
        request.LANGUAGE_CODE = chosen_lang
        if persist_cookie and hasattr(request, 'session'):
            request.session['django_language'] = chosen_lang

        response = self.get_response(request)
        if persist_cookie:
            response.set_cookie(
                settings.LANGUAGE_COOKIE_NAME,
                chosen_lang,
                max_age=getattr(settings, 'LANGUAGE_COOKIE_AGE', 31536000),
                path=getattr(settings, 'LANGUAGE_COOKIE_PATH', '/'),
                samesite=getattr(settings, 'LANGUAGE_COOKIE_SAMESITE', 'Lax'),
                secure=getattr(settings, 'SESSION_COOKIE_SECURE', False),
            )
        return response
