"""Helpers to extract interactive flip-cards from lesson HTML for the SRS trainer."""
import hashlib
import html as html_lib
import re
from django.utils import timezone
from django.utils.html import strip_tags

from apps.lessons.models import Lesson
from apps.lessons.templatetags.lesson_filters import localized
from .models import UserFlashcardSRS, UserLessonProgress

FLIP_CARD_RE = re.compile(
    r'<div[^>]*class="[^"]*flip-card-front[^"]*"[^>]*>(.*?)</div>\s*'
    r'<div[^>]*class="[^"]*flip-card-back[^"]*"[^>]*>(.*?)</div>',
    re.S | re.I,
)
STRONG_RE = re.compile(r'<strong[^>]*>(.*?)</strong>', re.S | re.I)
SPAN_RE = re.compile(r'<span[^>]*>(.*?)</span>', re.S | re.I)


def _clean_text(raw: str) -> str:
    return re.sub(r'\s+', ' ', html_lib.unescape(strip_tags(raw or ''))).strip()


def extract_flashcards_from_html(content_html: str) -> list[dict]:
    """Parse .flip-card blocks from lesson HTML into structured card dicts."""
    cards = []
    if not content_html:
        return cards
    for front_html, back_html in FLIP_CARD_RE.findall(content_html):
        front_m = STRONG_RE.search(front_html)
        back_m = STRONG_RE.search(back_html)
        note_m = SPAN_RE.search(back_html)

        front_text = _clean_text(front_m.group(1) if front_m else front_html)[:250]
        back_fr = _clean_text(back_m.group(1) if back_m else back_html)[:250]
        back_note = _clean_text(note_m.group(1) if note_m else '')[:250]

        if front_text and back_fr:
            cards.append({
                'front_text': front_text,
                'back_fr': back_fr,
                'back_note': back_note,
            })
    return cards


def make_card_key(lesson_slug: str, back_fr: str) -> str:
    raw = f"{lesson_slug}::{back_fr.strip().lower()}".encode('utf-8')
    return hashlib.sha256(raw).hexdigest()[:32]


def build_srs_deck_for_user(user, limit: int = 12) -> list[dict]:
    """Build a review deck combining due SRS cards + fresh cards from user's lessons."""
    today = timezone.localdate()
    deck = []
    seen_keys = set()

    # 1. Due cards already in SRS
    due_qs = (
        UserFlashcardSRS.objects.filter(user=user, next_review_date__lte=today)
        .select_related('lesson')
        .order_by('next_review_date', 'id')[:limit]
    )
    for card in due_qs:
        seen_keys.add(card.card_key)
        deck.append({
            'card_key': card.card_key,
            'lesson_id': card.lesson.data_lesson_id,
            'lesson_title': localized(card.lesson, 'title'),
            'front_text': card.front_text,
            'back_fr': card.back_fr,
            'back_note': card.back_note,
            'is_new': False,
            'interval_days': card.interval_days,
        })

    if len(deck) >= limit:
        return deck

    # 2. Existing keys so we don't duplicate cards already scheduled for future
    all_user_keys = set(
        UserFlashcardSRS.objects.filter(user=user).values_list('card_key', flat=True)
    )

    # Prefer completed lessons, then fall back to starter A1 lessons
    completed_lesson_ids = list(
        UserLessonProgress.objects.filter(user=user, is_completed=True)
        .order_by('-updated_at')
        .values_list('lesson_id', flat=True)[:15]
    )
    candidate_lessons = list(Lesson.objects.filter(id__in=completed_lesson_ids))
    if len(candidate_lessons) < 8:
        extra = list(
            Lesson.objects.exclude(id__in=completed_lesson_ids)
            .order_by('order')[:15]
        )
        candidate_lessons.extend(extra)

    for lesson in candidate_lessons:
        if len(deck) >= limit:
            break
        loc_html = localized(lesson, 'content_html')
        loc_title = localized(lesson, 'title')
        for c in extract_flashcards_from_html(loc_html):
            if len(deck) >= limit:
                break
            key = make_card_key(lesson.data_lesson_id, c['back_fr'])
            if key in all_user_keys or key in seen_keys:
                continue
            seen_keys.add(key)
            deck.append({
                'card_key': key,
                'lesson_id': lesson.data_lesson_id,
                'lesson_title': loc_title,
                'front_text': c['front_text'],
                'back_fr': c['back_fr'],
                'back_note': c['back_note'],
                'is_new': True,
                'interval_days': 0,
            })

    return deck
