import re
from xml.sax.saxutils import escape
from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.urls import reverse
from django.utils.html import strip_tags
from apps.lessons.models import Lesson
from apps.lessons.selectors import get_lessons_list, get_topics_with_lessons
from apps.lessons.templatetags.lesson_filters import localized
from apps.users.models import UserLearningStats


def _extract_meta_description(html_content: str) -> str:
    text = re.sub(r'\s+', ' ', strip_tags(html_content or '')).strip()
    if len(text) > 160:
        return text[:157].rstrip() + '...'
    return text


def index(request, lesson_slug=None):
    lessons = get_lessons_list()
    topics = get_topics_with_lessons()

    selected_lesson = None
    if lesson_slug:
        selected_lesson = next(
            (l for l in lessons if l.data_lesson_id == lesson_slug),
            None,
        )
        if selected_lesson is None:
            raise Http404("Lesson not found")

    if selected_lesson:
        lesson_title = localized(selected_lesson, 'title')
        page_title = f"{lesson_title} — FrenchLessons"
        meta_description = _extract_meta_description(
            localized(selected_lesson, 'content_html')
        )
        canonical_path = reverse(
            'core:lesson_detail', kwargs={'lesson_slug': selected_lesson.data_lesson_id}
        )
    else:
        page_title = "FrenchLessons"
        meta_description = (
            "Interactive multilingual platform for learning French & Belgian French "
            "(A1–A2): structured lessons, flashcards, audio pronunciation, and quizzes."
        )
        canonical_path = reverse('core:index')

    user_stats = None
    if getattr(request, 'user', None) and request.user.is_authenticated:
        user_stats, _ = UserLearningStats.objects.get_or_create(user=request.user)

    return render(request, 'core/index.html', {
        'lessons': lessons,
        'topics': topics,
        'initial_lesson_id': selected_lesson.data_lesson_id if selected_lesson else '',
        'page_title': page_title,
        'meta_description': meta_description,
        'canonical_url': request.build_absolute_uri(canonical_path),
        'user_stats': user_stats,
    })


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


def sitemap_xml(request):
    urls = [
        (request.build_absolute_uri(reverse('core:index')), None, '1.0'),
    ]
    for lesson in Lesson.objects.only('data_lesson_id', 'date_added').order_by('order'):
        loc = request.build_absolute_uri(
            reverse('core:lesson_detail', kwargs={'lesson_slug': lesson.data_lesson_id})
        )
        lastmod = lesson.date_added.strftime('%Y-%m-%d') if lesson.date_added else None
        urls.append((loc, lastmod, '0.8'))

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
