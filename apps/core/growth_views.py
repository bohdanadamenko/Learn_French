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
from django.db import DatabaseError
from django.http import Http404, JsonResponse
from django.shortcuts import render
from django.utils import timezone
from django.views.decorators.http import require_POST

from apps.lessons.fixture_fallback import get_fallback_lessons, get_fallback_questions
from apps.lessons.models import Lesson
from apps.lessons.selectors import get_lessons_count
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
    try:
        lesson_map = {
            l.data_lesson_id: localized(l, 'title')
            for l in Lesson.objects.filter(data_lesson_id__in=lesson_ids)
        }
    except DatabaseError:
        lesson_map = {
            l.data_lesson_id: localized(l, 'title')
            for l in get_fallback_lessons()
            if l.data_lesson_id in lesson_ids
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


DELF_LISTENING_BANK = {
    'a1': [
        {
            'audio_text': "Bonjour ! Je m'appelle Claire et j'habite à Bruxelles depuis deux ans.",
            'lesson_id': 'lesson-self-presentation',
            'prompt': {
                'ru': 'Аудирование: Где живёт Клер?',
                'uk': 'Аудіювання: Де живе Клер?',
                'en': 'Listening: Where does Claire live?',
                'fr': 'Compréhension orale : Où habite Claire ?',
            },
            'choices': ['À Bruxelles', 'À Paris', 'À Lyon', 'À Liège'],
            'correct': 0,
        },
        {
            'audio_text': "Excusez-moi, un café et deux croissants, s'il vous plaît. Ça fait septante-cinq centimes ? Non, six euros.",
            'lesson_id': 'lesson-cafe',
            'prompt': {
                'ru': 'Аудирование: Что заказал клиент в кафе?',
                'uk': 'Аудіювання: Що замовив клієнт у кафе?',
                'en': 'Listening: What did the customer order?',
                'fr': 'Compréhension orale : Que commande le client ?',
            },
            'choices': ['Un café et deux croissants', 'Deux cafés et un croissant', 'Un thé et une tarte', 'Un jus d’orange'],
            'correct': 0,
        },
        {
            'audio_text': "Le train pour Gand part à quatorze heures trente, voie quatre.",
            'lesson_id': 'lesson-transport-be',
            'prompt': {
                'ru': 'Аудирование: Во сколько отправляется поезд в Гент?',
                'uk': 'Аудіювання: О котрій відправляється поїзд до Гента?',
                'en': 'Listening: What time does the train to Ghent depart?',
                'fr': 'Compréhension orale : À quelle heure part le train pour Gand ?',
            },
            'choices': ['14h30', '14h04', '16h30', '13h45'],
            'correct': 0,
        },
    ],
    'a2': [
        {
            'audio_text': "Hier soir, nous sommes allés au cinéma à Namur, puis nous avons mangé des frites sur la grand-place.",
            'lesson_id': 'lesson-passe-compose',
            'prompt': {
                'ru': 'Аудирование: Куда они пошли вчера вечером перед ужином?',
                'uk': 'Аудіювання: Куди вони пішли вчора ввечері перед вечерею?',
                'en': 'Listening: Where did they go last night before eating?',
                'fr': 'Compréhension orale : Où sont-ils allés hier soir avant de manger ?',
            },
            'choices': ['Au cinéma', 'Au musée', 'À la gare', 'À la piscine'],
            'correct': 0,
        },
        {
            'audio_text': "J'ai rendez-vous à la commune jeudi matin à neuf heures pour renouveler ma carte de séjour.",
            'lesson_id': 'lesson-commune',
            'prompt': {
                'ru': 'Аудирование: Зачем человек идёт в коммуну в четверг?',
                'uk': 'Аудіювання: Навіщо людина йде до комуни в четвер?',
                'en': 'Listening: Why is the speaker going to the commune on Thursday?',
                'fr': 'Compréhension orale : Pourquoi va-t-il à la commune jeudi ?',
            },
            'choices': ['Pour renouveler sa carte de séjour', 'Pour payer une amende', 'Pour ouvrir un compte bancaire', 'Pour chercher un colis'],
            'correct': 0,
        },
        {
            'audio_text': "Quand j'étais enfant, j'allais toujours chez mes grands-parents pendant les vacances d'été.",
            'lesson_id': 'lesson-imparfait',
            'prompt': {
                'ru': 'Аудирование: Куда рассказчик ездил летом в детстве?',
                'uk': 'Аудіювання: Куди оповідач їздив улітку в дитинстві?',
                'en': 'Listening: Where did the speaker go during summer holidays as a child?',
                'fr': 'Compréhension orale : Où allait-il pendant les vacances d’été ?',
            },
            'choices': ['Chez ses grands-parents', 'À la montagne seul', 'À l’école d’été', 'À l’hôtel'],
            'correct': 0,
        },
    ],
    'b1': [
        {
            'audio_text': "Bien que le télétravail soit très apprécié en Belgique, beaucoup d'employés souhaitent garder deux jours au bureau pour la cohésion d'équipe.",
            'lesson_id': 'lesson-b1-pro-belgium',
            'prompt': {
                'ru': 'Аудирование (B1): Почему многие сотрудники хотят оставаться в офисе 2 дня в неделю?',
                'uk': 'Аудіювання (B1): Чому багато працівників хочуть бути в офісі 2 дні на тиждень?',
                'en': 'Listening (B1): Why do many employees want to keep 2 days at the office?',
                'fr': 'Compréhension orale (B1) : Pourquoi veulent-ils garder deux jours au bureau ?',
            },
            'choices': ["Pour la cohésion d'équipe", 'Parce que le télétravail est interdit', 'Pour éviter les transports', 'Pour gagner une prime'],
            'correct': 0,
        },
        {
            'audio_text': "Si j'avais su que la réunion était annulée, je ne serais pas venu aussi tôt ce matin.",
            'lesson_id': 'lesson-b1-conditionnel-passe',
            'prompt': {
                'ru': 'Аудирование (B1): Что выражает эта фраза?',
                'uk': 'Аудіювання (B1): Що виражає ця фраза?',
                'en': 'Listening (B1): What does this sentence express?',
                'fr': 'Compréhension orale (B1) : Qu’exprime cette phrase ?',
            },
            'choices': ['Un regret sur le passé', 'Un projet futur certain', 'Un ordre direct', 'Une habitude quotidienne'],
            'correct': 0,
        },
        {
            'audio_text': "Il faut que nous envoyions le dossier complet avant vendredi afin que votre demande soit traitée rapidement.",
            'lesson_id': 'lesson-b1-subjonctif',
            'prompt': {
                'ru': 'Аудирование (B1): Что нужно сделать до пятницы?',
                'uk': 'Аудіювання (B1): Що потрібно зробити до п’ятниці?',
                'en': 'Listening (B1): What must be done before Friday?',
                'fr': 'Compréhension orale (B1) : Que faut-il faire avant vendredi ?',
            },
            'choices': ['Envoyer le dossier complet', 'Annuler la demande', 'Appeler le directeur', 'Changer d’adresse'],
            'correct': 0,
        },
    ],
}


def delf_mock_exam(request, level='a1'):
    """Timed 15-question DELF A1 / A2 / B1 mock exam with Listening + DB quiz questions."""
    lvl = (level or 'a1').lower()
    if lvl not in ('a1', 'a2', 'b1'):
        raise Http404("Unknown DELF level")

    is_pro = bool(request.user.is_authenticated and getattr(request.user, 'is_pro', False))
    pro_locked = lvl == 'b1' and not is_pro

    active_lang = (getattr(request, 'LANGUAGE_CODE', None) or 'uk').split('-')[0]
    if active_lang not in ('ru', 'uk', 'en', 'fr'):
        active_lang = 'uk'

    try:
        qs = Question.objects.select_related('lesson').prefetch_related('choices')
        if lvl == 'b1':
            qs = qs.filter(lesson__data_lesson_id__startswith='lesson-b1-')
        elif lvl == 'a2':
            qs = qs.filter(lesson__data_lesson_id__in=A2_LESSON_SLUGS)
        else:
            qs = qs.exclude(lesson__data_lesson_id__in=A2_LESSON_SLUGS).exclude(lesson__data_lesson_id__startswith='lesson-b1-')
        all_questions = list(qs)
    except DatabaseError:
        fb_qs = get_fallback_questions()
        if lvl == 'b1':
            all_questions = [q for q in fb_qs if q.lesson and q.lesson.data_lesson_id.startswith('lesson-b1-')]
        elif lvl == 'a2':
            all_questions = [q for q in fb_qs if q.lesson and q.lesson.data_lesson_id in A2_LESSON_SLUGS]
        else:
            all_questions = [
                q for q in fb_qs
                if q.lesson and q.lesson.data_lesson_id not in A2_LESSON_SLUGS and not q.lesson.data_lesson_id.startswith('lesson-b1-')
            ]

    rng = random.Random()
    exam_questions = []

    # Prepend 3 Listening Comprehension (Compréhension orale) questions
    for lq in DELF_LISTENING_BANK.get(lvl, []):
        choices = list(enumerate(lq['choices']))
        rng.shuffle(choices)
        new_correct = next(i for i, (orig_i, _) in enumerate(choices) if orig_i == lq['correct'])
        exam_questions.append({
            'lesson_id': lq['lesson_id'],
            'lesson_title': 'Compréhension orale · ' + lvl.upper(),
            'audio_text': lq['audio_text'],
            'text': lq['prompt'].get(active_lang, lq['prompt']['en']),
            'choices': [txt for _, txt in choices],
            'correct': new_correct,
        })

    rng.shuffle(all_questions)
    selected = all_questions[:12]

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
        'pro_locked': pro_locked,
        'is_pro': is_pro,
        'questions_json': json.dumps(exam_questions, ensure_ascii=False),
        'total_questions': len(exam_questions),
        'duration_minutes': 15 if lvl == 'a1' else (20 if lvl == 'a2' else 25),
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
    elif passed and level == 'b1' and not stats.delf_b1_passed:
        stats.delf_b1_passed = True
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
    return render(request, 'core/for_teachers.html', {
        'total_lessons': get_lessons_count(),
    })


def pricing_page(request):
    """Freemium / Student Pro / Teacher Pro pricing page."""
    return render(request, 'core/pricing.html', {
        'total_lessons': get_lessons_count(),
    })


@login_required(login_url='users:login')
def certificate_view(request, level='a1'):
    """Printable / PDF-saveable named Certificate of Achievement (A1 / A2 / B1)."""
    lvl = (level or 'a1').lower()
    if lvl not in ('a1', 'a2', 'b1'):
        raise Http404("Unknown certificate level")

    user = request.user
    full_name = f"{user.first_name} {user.last_name}".strip() or user.username
    completed_count = UserLessonProgress.objects.filter(user=user, is_completed=True).count()
    total_lessons = Lesson.objects.count()
    overall_pct = round((completed_count / total_lessons) * 100) if total_lessons else 0
    stats, _ = UserLearningStats.objects.get_or_create(user=user)
    delf_passed = (
        stats.delf_a1_passed if lvl == 'a1'
        else (stats.delf_a2_passed if lvl == 'a2' else stats.delf_b1_passed)
    )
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
