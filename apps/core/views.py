import re
from xml.sax.saxutils import escape
from django.conf import settings
from django.db import DatabaseError
from django.db.models import Q
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import render
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import translation
from django.utils.html import strip_tags
from apps.lessons.models import Lesson, Topic
from apps.lessons.selectors import get_lesson_with_quiz, get_topics_with_lessons
from apps.lessons.templatetags.lesson_filters import localized
from apps.users.models import UserLearningStats

SUPPORTED_LANG_CODES = ('uk', 'ru', 'en', 'fr')
OG_LOCALE_MAP = {
    'uk': 'uk_UA',
    'ru': 'ru_RU',
    'en': 'en_US',
    'fr': 'fr_BE',
}


def _is_pro_lesson(lesson) -> bool:
    if not lesson:
        return False
    if (lesson.data_lesson_id or '').startswith('lesson-b1-'):
        return True
    topic = getattr(lesson, 'topic', None)
    return bool(topic and topic.slug == 'b1')


def _user_can_access_lesson(user, lesson) -> bool:
    if not _is_pro_lesson(lesson):
        return True
    return bool(user and user.is_authenticated and getattr(user, 'is_pro', False))


def _extract_meta_description(html_content: str) -> str:
    text = re.sub(r'\s+', ' ', strip_tags(html_content or '')).strip()
    if len(text) > 160:
        return text[:157].rstrip() + '...'
    return text


def _build_hreflang_links(request, topic_slug=None, lesson_slug=None):
    links = []
    for code in SUPPORTED_LANG_CODES:
        if topic_slug:
            path = reverse(
                'core:section_detail_lang',
                kwargs={'lang_code': code, 'topic_slug': topic_slug},
            )
        elif lesson_slug:
            path = reverse(
                'core:lesson_detail_lang',
                kwargs={'lang_code': code, 'lesson_slug': lesson_slug},
            )
        else:
            path = reverse('core:index_lang', kwargs={'lang_code': code})
        links.append({'lang': code, 'url': request.build_absolute_uri(path)})

    if topic_slug:
        default_path = reverse('core:section_detail', kwargs={'topic_slug': topic_slug})
    elif lesson_slug:
        default_path = reverse('core:lesson_detail', kwargs={'lesson_slug': lesson_slug})
    else:
        default_path = reverse('core:index')
    links.append({'lang': 'x-default', 'url': request.build_absolute_uri(default_path)})
    return links, default_path


def index(request, lang_code=None, topic_slug=None, lesson_slug=None):
    if lang_code:
        if lang_code not in SUPPORTED_LANG_CODES:
            raise Http404("Unsupported language")
        translation.activate(lang_code)
        request.LANGUAGE_CODE = lang_code

    active_lang = (getattr(request, 'LANGUAGE_CODE', None) or translation.get_language() or 'uk').split('-')[0]

    topics = list(get_topics_with_lessons())

    selected_topic = None
    selected_lesson = None

    if topic_slug:
        normalized_slug = topic_slug.strip().lower()
        selected_topic = next(
            (t for t in topics if t.slug == normalized_slug or f"topic-{t.order}" == normalized_slug),
            None,
        )
        if selected_topic is None:
            raise Http404("Section not found")
        topic_lessons = list(selected_topic.lessons.all())
        if topic_lessons:
            selected_lesson = get_lesson_with_quiz(topic_lessons[0].data_lesson_id)

    if lesson_slug:
        selected_lesson = get_lesson_with_quiz(lesson_slug)
        if selected_lesson is None:
            raise Http404("Lesson not found")

    active_lesson = selected_lesson
    if active_lesson is None:
        first_slug = None
        for t in topics:
            t_lessons = list(t.lessons.all())
            if t_lessons:
                first_slug = t_lessons[0].data_lesson_id
                break
        active_lesson = get_lesson_with_quiz(first_slug)

    lessons = [active_lesson] if active_lesson else []

    if selected_topic:
        topic_title = f"{selected_topic.emoji} {localized(selected_topic, 'title')}"
        page_title = f"{topic_title} — FrenchLessons"
        sample_titles = ", ".join(
            localized(l, 'title') for l in list(selected_topic.lessons.all())[:4]
        )
        meta_description = _extract_meta_description(f"{topic_title}: {sample_titles}")
        canonical_path = (
            reverse(
                'core:section_detail_lang',
                kwargs={'lang_code': active_lang, 'topic_slug': selected_topic.slug},
            )
            if lang_code
            else reverse('core:section_detail', kwargs={'topic_slug': selected_topic.slug})
        )
    elif selected_lesson:
        lesson_title = localized(selected_lesson, 'title')
        page_title = f"{lesson_title} — FrenchLessons"
        meta_description = _extract_meta_description(
            localized(selected_lesson, 'content_html')
        )
        canonical_path = (
            reverse(
                'core:lesson_detail_lang',
                kwargs={'lang_code': active_lang, 'lesson_slug': selected_lesson.data_lesson_id},
            )
            if lang_code
            else reverse('core:lesson_detail', kwargs={'lesson_slug': selected_lesson.data_lesson_id})
        )
    else:
        page_title = "FrenchLessons"
        meta_description = (
            "Interactive multilingual platform for learning French & Belgian French "
            "(A1–A2): structured lessons, flashcards, audio pronunciation, and quizzes."
        )
        canonical_path = (
            reverse('core:index_lang', kwargs={'lang_code': active_lang})
            if lang_code
            else reverse('core:index')
        )

    hreflang_links, lang_neutral_path = _build_hreflang_links(
        request,
        topic_slug=selected_topic.slug if selected_topic else None,
        lesson_slug=(selected_lesson.data_lesson_id if selected_lesson and not selected_topic else None),
    )

    user_stats = None
    if getattr(request, 'user', None) and request.user.is_authenticated:
        try:
            user_stats, _ = UserLearningStats.objects.get_or_create(user=request.user)
        except DatabaseError:
            user_stats = None

    is_active_lesson_locked = bool(active_lesson and not _user_can_access_lesson(getattr(request, 'user', None), active_lesson))

    response = render(request, 'core/index.html', {
        'lessons': lessons,
        'topics': topics,
        'is_lesson_locked': is_active_lesson_locked,
        'initial_topic_slug': selected_topic.slug if selected_topic else '',
        'initial_lesson_id': (selected_lesson.data_lesson_id if selected_lesson else (active_lesson.data_lesson_id if active_lesson else '')),
        'page_title': page_title,
        'meta_description': meta_description,
        'canonical_url': request.build_absolute_uri(canonical_path),
        'og_locale': OG_LOCALE_MAP.get(active_lang, 'uk_UA'),
        'hreflang_links': hreflang_links,
        'lang_switch_next': lang_neutral_path,
        'user_stats': user_stats,
    })
    if not (getattr(request, 'user', None) and request.user.is_authenticated):
        response['Cache-Control'] = 'public, s-maxage=300, stale-while-revalidate=86400'
    return response


def lesson_card_fragment(request, lesson_slug, lang_code=None):
    """Lightweight JSON endpoint returning a single rendered lesson card for lazy-loading."""
    if lang_code:
        if lang_code not in SUPPORTED_LANG_CODES:
            raise Http404("Unsupported language")
        translation.activate(lang_code)
        request.LANGUAGE_CODE = lang_code

    active_lang = (getattr(request, 'LANGUAGE_CODE', None) or translation.get_language() or 'uk').split('-')[0]
    lesson = get_lesson_with_quiz(lesson_slug)
    if lesson is None:
        raise Http404("Lesson not found")

    is_locked = not _user_can_access_lesson(getattr(request, 'user', None), lesson)
    html = render_to_string(
        'components/lesson_card.html',
        {
            'lesson': lesson,
            'LANGUAGE_CODE': active_lang,
            'initial_lesson_id': '',
            'is_lesson_locked': is_locked,
        },
        request=request,
    )
    response = JsonResponse({
        'lesson_id': lesson.data_lesson_id,
        'title': localized(lesson, 'title'),
        'is_locked': is_locked,
        'html': html,
    })
    if not _is_pro_lesson(lesson):
        response['Cache-Control'] = 'public, max-age=300, s-maxage=3600, stale-while-revalidate=86400'
    else:
        response['Cache-Control'] = 'private, no-store'
    return response


def search_lessons_api(request, lang_code=None):
    """Full-text search across all lessons' titles and HTML bodies for the active language."""
    if lang_code:
        if lang_code not in SUPPORTED_LANG_CODES:
            raise Http404("Unsupported language")
        active_lang = lang_code
    else:
        active_lang = (getattr(request, 'LANGUAGE_CODE', None) or translation.get_language() or 'uk').split('-')[0]
    if active_lang not in SUPPORTED_LANG_CODES:
        active_lang = 'uk'

    q = (request.GET.get('q') or '').strip()
    if len(q) < 2:
        return JsonResponse({'query': q, 'matches': []})

    title_field = f'title_{active_lang}__icontains'
    body_field = f'content_html_{active_lang}__icontains'
    try:
        matches = list(
            Lesson.objects.filter(
                Q(**{title_field: q})
                | Q(**{body_field: q})
                | Q(title_fr__icontains=q)
                | Q(content_html_fr__icontains=q)
            )
            .values_list('data_lesson_id', flat=True)
            .distinct()[:50]
        )
    except DatabaseError:
        from apps.lessons.fixture_fallback import get_fallback_lessons
        ql = q.lower()
        matches = []
        for l in get_fallback_lessons():
            hay = " ".join([
                getattr(l, f'title_{active_lang}', '') or '',
                getattr(l, f'content_html_{active_lang}', '') or '',
                l.title_fr or '',
                l.content_html_fr or '',
            ]).lower()
            if ql in hay:
                matches.append(l.data_lesson_id)
                if len(matches) >= 50:
                    break
    resp = JsonResponse({'query': q, 'matches': matches})
    resp['Cache-Control'] = 'public, max-age=60, s-maxage=300'
    return resp


def robots_txt(request):
    sitemap_url = request.build_absolute_uri(reverse('core:sitemap_xml'))
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin/",
        "Disallow: /auth/api/",
        f"Sitemap: {sitemap_url}",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")


def manifest_json(request):
    """Web App Manifest for PWA installation on iOS and Android."""
    manifest = {
        "name": "FrenchLessons — Belgique",
        "short_name": "FrenchLessons",
        "description": "Interactive French A1-B1 & Belgian French lessons, flashcards, quizzes, and classrooms.",
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "background_color": "#0F172A",
        "theme_color": "#007AFF",
        "icons": [
            {
                "src": "/static/core/images/belgian_logo.svg",
                "sizes": "any",
                "type": "image/svg+xml",
                "purpose": "any maskable",
            },
            {
                "src": "/static/favicon.ico",
                "sizes": "48x48",
                "type": "image/x-icon",
            },
        ],
    }
    resp = JsonResponse(manifest)
    resp['Content-Type'] = 'application/manifest+json; charset=utf-8'
    resp['Cache-Control'] = 'public, max-age=86400'
    return resp


def service_worker_js(request):
    """Lightweight network-first service worker for PWA installability."""
    sw_code = (
        "const CACHE_NAME = 'frenchlessons-pwa-v1';\n"
        "self.addEventListener('install', () => self.skipWaiting());\n"
        "self.addEventListener('activate', (e) => e.waitUntil(self.clients.claim()));\n"
        "self.addEventListener('fetch', (e) => {\n"
        "  if (e.request.method !== 'GET') return;\n"
        "  const url = new URL(e.request.url);\n"
        "  if (url.origin !== self.location.origin) return;\n"
        "  if (url.pathname.startsWith('/static/')) {\n"
        "    e.respondWith(\n"
        "      caches.open(CACHE_NAME).then((cache) =>\n"
        "        cache.match(e.request).then((cached) => {\n"
        "          const fetched = fetch(e.request).then((res) => {\n"
        "            if (res && res.ok) cache.put(e.request, res.clone());\n"
        "            return res;\n"
        "          }).catch(() => cached);\n"
        "          return cached || fetched;\n"
        "        })\n"
        "      )\n"
        "    );\n"
        "  }\n"
        "});\n"
    )
    resp = HttpResponse(sw_code, content_type='application/javascript; charset=utf-8')
    resp['Service-Worker-Allowed'] = '/'
    resp['Cache-Control'] = 'no-cache'
    return resp


def sitemap_xml(request):
    urls = [
        (request.build_absolute_uri(reverse('core:index')), None, '1.0'),
        (request.build_absolute_uri(reverse('core:placement_test')), None, '0.9'),
        (request.build_absolute_uri(reverse('core:delf_mock', kwargs={'level': 'a1'})), None, '0.8'),
        (request.build_absolute_uri(reverse('core:delf_mock', kwargs={'level': 'a2'})), None, '0.8'),
        (request.build_absolute_uri(reverse('core:for_teachers')), None, '0.9'),
        (request.build_absolute_uri(reverse('core:pricing')), None, '0.8'),
        (request.build_absolute_uri(reverse('core:dialogue_trainer')), None, '0.8'),
        (request.build_absolute_uri(reverse('core:speech_trainer')), None, '0.8'),
        (request.build_absolute_uri(reverse('core:verbs_trainer')), None, '0.8'),
        (request.build_absolute_uri(reverse('core:seo_belgian_french')), None, '0.9'),
        (request.build_absolute_uri(reverse('core:seo_delf_prep')), None, '0.9'),
        (request.build_absolute_uri(reverse('core:seo_french_belgium')), None, '0.9'),
    ]
    for topic in Topic.objects.all().order_by('order'):
        urls.append((
            request.build_absolute_uri(
                reverse('core:section_detail', kwargs={'topic_slug': topic.slug})
            ),
            None,
            '0.9',
        ))
        for code in SUPPORTED_LANG_CODES:
            urls.append((
                request.build_absolute_uri(
                    reverse(
                        'core:section_detail_lang',
                        kwargs={'lang_code': code, 'topic_slug': topic.slug},
                    )
                ),
                None,
                '0.9',
            ))

    for lesson in Lesson.objects.only('data_lesson_id', 'date_added').order_by('order'):
        lastmod = lesson.date_added.strftime('%Y-%m-%d') if lesson.date_added else None
        urls.append((
            request.build_absolute_uri(
                reverse('core:lesson_detail', kwargs={'lesson_slug': lesson.data_lesson_id})
            ),
            lastmod,
            '0.8',
        ))
        for code in SUPPORTED_LANG_CODES:
            urls.append((
                request.build_absolute_uri(
                    reverse(
                        'core:lesson_detail_lang',
                        kwargs={'lang_code': code, 'lesson_slug': lesson.data_lesson_id},
                    )
                ),
                lastmod,
                '0.8',
            ))

    xml_items = []
    for loc, lastmod, priority in urls:
        lastmod_tag = f"<lastmod>{lastmod}</lastmod>" if lastmod else ""
        xml_items.append(
            f"  <url><loc>{escape(loc)}</loc>{lastmod_tag}<priority>{priority}</priority></url>"
        )

    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(xml_items)
        + "\n</urlset>"
    )
    return HttpResponse(xml, content_type="application/xml; charset=utf-8")


def custom_404(request, exception):
    """Custom 404 error page"""
    return render(request, '404.html', status=404)


def custom_500(request):
    """Custom 500 error page"""
    return render(request, '500.html', status=500)
