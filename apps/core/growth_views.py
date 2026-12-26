"""Growth, B2B, Assessment & Monetization views:
- Placement Test (CEFR A0 / A1 / A2 diagnostic + recommended lessons)
- DELF A1 / A2 Timed Mock Exam (drawn from verified DB quiz questions)
- Named Printable / PDF Certificate (A1 / A2)
- B2B Landing Page (/for-teachers/)
- Pricing & Plans Page (/pricing/)
"""
import json
import random
from django.contrib.auth.decorators import login_required
from django.http import Http404, JsonResponse
from django.shortcuts import render
from django.utils import timezone
from django.views.decorators.http import require_POST

from apps.lessons.models import Lesson
from apps.lessons.templatetags.lesson_filters import localized
from apps.quizzes.models import Question
from apps.users.models import UserLearningStats, UserLessonProgress

# Curated 12-question CEFR Placement Test (4x A1-start, 4x A1-core, 4x A2)
PLACEMENT_QUESTIONS = [
    # --- A1 Starter ---
    {
        'level': 'A1',
        'lesson_id': 'lesson-articles-basic',
        'prompt': "Je n'ai pas ___ voiture.",
        'choices': ['de', 'une', 'la', 'des'],
        'correct': 0,
    },
    {
        'level': 'A1',
        'lesson_id': 'lesson3',
        'prompt': "Nous ___ contents d'habiter en Belgique.",
        'choices': ['sommes', 'êtes', 'avons', 'sont'],
        'correct': 0,
    },
    {
        'level': 'A1',
        'lesson_id': 'lesson-cest-il-y-a',
        'prompt': "Marie ? ___ architecte à Bruxelles.",
        'choices': ['Elle est', "C'est", 'Il y a', 'Elle a'],
        'correct': 0,
    },
    {
        'level': 'A1',
        'lesson_id': 'lesson-numbers-100',
        'prompt': "Comment dit-on 70 et 90 en Belgique 🇧🇪 ?",
        'choices': ['septante et nonante', 'soixante-dix et quatre-vingts', 'septante et huitante', 'soixante et nonante'],
        'correct': 0,
    },
    # --- A1 Core ---
    {
        'level': 'A1',
        'lesson_id': 'lesson-pronouns-toniques',
        'prompt': "Je vais au cinéma avec ___ (Paul).",
        'choices': ['lui', 'il', 'le', 'eux'],
        'correct': 0,
    },
    {
        'level': 'A1',
        'lesson_id': 'lesson-question-words',
        'prompt': "___ langues parles-tu ?",
        'choices': ['Quelles', 'Quels', 'Quelle', 'Quel'],
        'correct': 0,
    },
    {
        'level': 'A1',
        'lesson_id': 'lesson-imperatif',
        'prompt': "Impératif (tu) du verbe « parler » : « ___ plus lentement ! »",
        'choices': ['Parle', 'Parles', 'Tu parle', 'Parler'],
        'correct': 0,
    },
    {
        'level': 'A1',
        'lesson_id': 'lesson-passe-compose',
        'prompt': "Hier, elle ___ arrivée à Bruxelles en train.",
        'choices': ['est', 'a', 'était', 'va'],
        'correct': 0,
    },
    # --- A2 Elementary ---
    {
        'level': 'A2',
        'lesson_id': 'lesson-comparatif-superlatif',
        'prompt': "Ce chocolat belge est ___ que l'autre.",
        'choices': ['meilleur', 'plus bon', 'mieux', 'le plus bon'],
        'correct': 0,
    },
    {
        'level': 'A2',
        'lesson_id': 'lesson-time-markers',
        'prompt': "J'étudie le français ___ six mois (et j'étudie toujours).",
        'choices': ['depuis', 'il y a', 'dans', 'pour'],
        'correct': 0,
    },
    {
        'level': 'A2',
        'lesson_id': 'lesson-relatifs-qui-que-ou',
        'prompt': "Voici le film ___ j'ai regardé hier soir.",
        'choices': ['que', 'qui', 'où', 'quoi'],
        'correct': 0,
    },
    {
        'level': 'A2',
        'lesson_id': 'lesson-complex-negation',
        'prompt': "Passé Composé : « Je n'ai ___ vu dans la rue. » (никого)",
        'choices': ['vu personne (Je n’ai vu personne)', 'personne vu', 'pas vu personne', 'rien personne'],
        'correct': 0,
    },
]

A2_LESSON_SLUGS = {
    'lesson-complex-negation', 'lesson-pronouns-cod-coi', 'lesson-pronouns-y-en',
    'lesson-comparatif-superlatif', 'lesson-relatifs-qui-que-ou', 'lesson-time-markers',
    'lesson-adverbs-quantity', 'lesson-indefinites-tout-chaque', 'lesson-connectors-si-clauses',
    'lesson-savoir-connaitre-3rd-group', 'lesson-passe-recent-present-continu',
    'lesson-imparfait', 'lesson-futur-simple', 'lesson-conditionnel', 'lesson-reported-speech-a2',
    'lesson-hobbies-sport', 'lesson-holidays-hotel', 'lesson-tech-internet',
    'lesson-emotions-opinion', 'lesson-writing-a2',
}


def placement_test(request):
    """3-minute CEFR A0 / A1 / A2 diagnostic test with personalized lesson recommendations."""
    lesson_ids = [q['lesson_id'] for q in PLACEMENT_QUESTIONS]
    lesson_map = {
        l.data_lesson_id: localized(l, 'title')
        for l in Lesson.objects.filter(data_lesson_id__in=lesson_ids)
    }

    enriched = []
    for idx, q in enumerate(PLACEMENT_QUESTIONS):
        # Shuffle choices deterministically per question index while tracking correct index
        choices = list(enumerate(q['choices']))
        rng = random.Random(42 + idx)
        rng.shuffle(choices)
        new_correct = next(i for i, (orig_i, _) in enumerate(choices) if orig_i == q['correct'])
        enriched.append({
            'id': idx + 1,
            'level': q['level'],
            'lesson_id': q['lesson_id'],
            'lesson_title': lesson_map.get(q['lesson_id'], q['lesson_id']),
            'prompt': q['prompt'],
            'choices': [text for _, text in choices],
            'correct': new_correct,
        })

    return render(request, 'core/placement_test.html', {
        'questions_json': json.dumps(enriched, ensure_ascii=False),
        'total_questions': len(enriched),
    })


def delf_mock_exam(request, level='a1'):
    """Timed 15-question DELF A1 or DELF A2 mock exam drawn from verified DB quizzes."""
    lvl = (level or 'a1').lower()
    if lvl not in ('a1', 'a2'):
        raise Http404("Unknown DELF level")

    qs = Question.objects.select_related('lesson').prefetch_related('choices')
    if lvl == 'a2':
        qs = qs.filter(lesson__data_lesson_id__in=A2_LESSON_SLUGS)
    else:
        qs = qs.exclude(lesson__data_lesson_id__in=A2_LESSON_SLUGS)

    all_questions = list(qs)
    rng = random.Random()
    rng.shuffle(all_questions)
    selected = all_questions[:15]

    exam_questions = []
    for q in selected:
        choices = list(q.choices.all())
        if len(choices) < 2:
            continue
        rng.shuffle(choices)
        correct_idx = next((i for i, c in enumerate(choices) if c.is_correct), 0)
        exam_questions.append({
            'lesson_id': q.lesson.data_lesson_id,
            'lesson_title': localized(q.lesson, 'title'),
            'text': localized(q, 'text'),
            'choices': [localized(c, 'text') for c in choices],
            'correct': correct_idx,
        })

    return render(request, 'core/delf_mock.html', {
        'level': lvl.upper(),
        'level_slug': lvl,
        'questions_json': json.dumps(exam_questions, ensure_ascii=False),
        'total_questions': len(exam_questions),
        'duration_minutes': 15 if lvl == 'a1' else 20,
    })


@require_POST
def delf_mock_complete(request):
    """Award XP when an authenticated user passes a DELF mock exam."""
    if not request.user.is_authenticated:
        return JsonResponse({'ok': True, 'authenticated': False})
    try:
        payload = json.loads(request.body.decode('utf-8') or '{}')
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    passed = bool(payload.get('passed'))
    level = (payload.get('level') or '').lower()
    stats, _ = UserLearningStats.objects.get_or_create(user=request.user)
    xp_gain = 100 if passed else 25
    if passed and level == 'a1' and not stats.delf_a1_passed:
        stats.delf_a1_passed = True
    elif passed and level == 'a2' and not stats.delf_a2_passed:
        stats.delf_a2_passed = True
    stats.record_activity(xp_gain=xp_gain, quiz_completed=True)
    return JsonResponse({
        'ok': True,
        'authenticated': True,
        'xp': stats.xp,
        'streak': stats.streak,
        'xp_gain': xp_gain,
    })


def for_teachers_landing(request):
    """B2B landing page for Belgian French teachers, tutors, and integration schools."""
    total_lessons = Lesson.objects.count()
    return render(request, 'core/for_teachers.html', {
        'total_lessons': total_lessons,
    })


def pricing_page(request):
    """Freemium / Student Pro / Teacher Pro pricing page."""
    return render(request, 'core/pricing.html', {
        'total_lessons': Lesson.objects.count(),
    })


@login_required(login_url='users:login')
def certificate_view(request, level='a1'):
    """Printable / PDF-saveable named Certificate of Achievement (A1 / A2)."""
    lvl = (level or 'a1').lower()
    if lvl not in ('a1', 'a2'):
        raise Http404("Unknown certificate level")

    user = request.user
    full_name = f"{user.first_name} {user.last_name}".strip() or user.username
    completed_count = UserLessonProgress.objects.filter(user=user, is_completed=True).count()
    total_lessons = Lesson.objects.count()
    overall_pct = round((completed_count / total_lessons) * 100) if total_lessons else 0
    stats, _ = UserLearningStats.objects.get_or_create(user=user)
    delf_passed = stats.delf_a1_passed if lvl == 'a1' else stats.delf_a2_passed
    is_eligible = bool(delf_passed or overall_pct >= 70 or user.is_staff)
    cert_code = f"FL-BE-{lvl.upper()}-{user.id:05d}"

    return render(request, 'core/certificate.html', {
        'level': lvl.upper(),
        'level_slug': lvl,
        'full_name': full_name,
        'completed_count': completed_count,
        'total_lessons': total_lessons,
        'overall_pct': overall_pct,
        'delf_passed': delf_passed,
        'is_eligible': is_eligible,
        'stats': stats,
        'cert_code': cert_code,
        'issue_date': timezone.localdate(),
    })
