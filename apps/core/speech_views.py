"""Interactive Listening & Pronunciation Trainer (Web Speech API, zero paid APIs)."""
import json
import random
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from apps.lessons.models import Lesson
from apps.lessons.templatetags.lesson_filters import localized
from apps.users.models import UserLearningStats
from apps.users.srs import extract_flashcards_from_html

FALLBACK_PHRASES = [
    {'fr': 'Bonjour, comment allez-vous ?', 'translation': 'Bonjour, comment allez-vous ?', 'note': 'Приветствие'},
    {'fr': 'Je voudrais un croissant, s’il vous plaît.', 'translation': 'I would like a croissant, please.', 'note': 'В пекарне'},
    {'fr': 'Où est la gare centrale ?', 'translation': 'Where is the central station?', 'note': 'В городе'},
    {'fr': 'Merci beaucoup, bonne journée !', 'translation': 'Thank you very much, have a nice day!', 'note': 'Вежливость'},
    {'fr': 'J’habite en Belgique depuis un an.', 'translation': 'I have lived in Belgium for a year.', 'note': 'О себе'},
    {'fr': 'Combien coûte ce billet ?', 'translation': 'How much does this ticket cost?', 'note': 'Покупки'},
    {'fr': 'Pouvez-vous répéter plus lentement ?', 'translation': 'Could you repeat more slowly?', 'note': 'Общение'},
    {'fr': 'Je prends le train à huit heures.', 'translation': 'I take the train at eight o’clock.', 'note': 'Транспорт'},
]


def _collect_phrases_for_level(level: str, limit: int = 12) -> list[dict]:
    all_lessons = list(Lesson.objects.select_related('topic').order_by('order'))
    if level == 'b1':
        qs = [l for l in all_lessons if l.topic and l.topic.slug == 'b1']
    elif level == 'a2':
        qs = [l for l in all_lessons if not (l.topic and l.topic.slug == 'b1') and l.order > 50]
    else:
        qs = [l for l in all_lessons if not (l.topic and l.topic.slug == 'b1') and l.order <= 50]

    pool = []
    seen = set()
    for lesson in qs:
        loc_html = localized(lesson, 'content_html')
        loc_title = localized(lesson, 'title')
        for card in extract_flashcards_from_html(loc_html):
            fr_text = card['back_fr'].strip()
            tr_text = card['front_text'].strip()
            key = fr_text.lower()
            # Keep clean, speakable phrases (not overly long paragraphs)
            if not fr_text or not tr_text or key in seen or len(fr_text) > 110:
                continue
            seen.add(key)
            pool.append({
                'fr': fr_text,
                'translation': tr_text,
                'note': card.get('back_note') or loc_title,
            })

    if len(pool) < 4:
        return FALLBACK_PHRASES[:limit]

    random.shuffle(pool)
    return pool[:limit]


def speech_trainer(request):
    requested_level = (request.GET.get('level') or 'a1').lower()
    if requested_level not in ('a1', 'a2', 'b1'):
        requested_level = 'a1'

    is_pro = bool(request.user.is_authenticated and getattr(request.user, 'is_pro', False))
    b1_locked = requested_level == 'b1' and not is_pro
    effective_level = 'a2' if b1_locked else requested_level

    phrases = _collect_phrases_for_level(effective_level, limit=12)

    return render(request, 'core/speech_trainer.html', {
        'level': effective_level,
        'requested_level': requested_level,
        'b1_locked': b1_locked,
        'is_pro': is_pro,
        'phrases': phrases,
    })


@require_POST
def speech_complete_api(request):
    """Award XP & update streak when an authenticated user completes a speech round."""
    if not request.user.is_authenticated:
        return JsonResponse({'ok': True, 'xp': 0, 'streak': 0, 'authenticated': False})

    try:
        payload = json.loads(request.body.decode('utf-8') or '{}')
    except (ValueError, UnicodeDecodeError):
        payload = {}

    score = int(payload.get('score', 0) or 0)
    xp_gain = 15 if score >= 7 else 10

    stats, _created = UserLearningStats.objects.get_or_create(user=request.user)
    stats.record_activity(xp_gain=xp_gain)
    return JsonResponse({
        'ok': True,
        'xp': stats.xp,
        'streak': stats.streak,
        'xp_gained': xp_gain,
        'authenticated': True,
    })
