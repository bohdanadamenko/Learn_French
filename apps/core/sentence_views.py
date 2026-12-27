"""Interactive Duolingo-style French Sentence Builder (/sentence-builder/)."""
import json
import random

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from apps.users.models import UserLearningStats

SENTENCE_BANK = [
    # --- A1 ---
    {
        'level': 'a1',
        'rule': 'Negation: ne + verb + pas',
        'prompt': {
            'ru': 'Я не говорю по-немецки.',
            'uk': 'Я не розмовляю німецькою.',
            'en': 'I do not speak German.',
            'fr': 'Forme négative : parler allemand (je).',
        },
        'tokens': ['Je', 'ne', 'parle', 'pas', 'allemand'],
        'distractors': ['non', 'parles'],
    },
    {
        'level': 'a1',
        'rule': 'Polite cafe order (Conditionnel)',
        'prompt': {
            'ru': 'Я хотел бы кофе и круассан, пожалуйста.',
            'uk': 'Я хотів би каву та круасан, будь ласка.',
            'en': 'I would like a coffee and a croissant, please.',
            'fr': 'Commander poliment au café.',
        },
        'tokens': ['Je', 'voudrais', 'un', 'café', 'et', 'un', 'croissant'],
        'distractors': ['veux', 'une'],
    },
    {
        'level': 'a1',
        'rule': 'Belgian numbers (septante)',
        'prompt': {
            'ru': 'Моему дедушке семьдесят лет (бельгийский вариант).',
            'uk': 'Моєму дідусю сімдесят років (бельгійський варіант).',
            'en': 'My grandfather is seventy years old (Belgian French).',
            'fr': 'Âge en français de Belgique (70 ans).',
        },
        'tokens': ['Mon', 'grand-père', 'a', 'septante', 'ans'],
        'distractors': ['est', 'nonante'],
    },
    {
        'level': 'a1',
        'rule': 'Futur Proche (aller + infinitif)',
        'prompt': {
            'ru': 'Завтра мы поедем в Брюссель.',
            'uk': 'Завтра ми поїдемо до Брюсселя.',
            'en': 'Tomorrow we are going to Brussels.',
            'fr': 'Futur proche : aller à Bruxelles (nous).',
        },
        'tokens': ['Demain', 'nous', 'allons', 'partir', 'à', 'Bruxelles'],
        'distractors': ['allons-nous', 'partons'],
    },
    {
        'level': 'a1',
        'rule': 'Question with Est-ce que',
        'prompt': {
            'ru': 'Вы живёте в Бельгии?',
            'uk': 'Ви живете в Бельгії?',
            'en': 'Do you live in Belgium?',
            'fr': 'Question avec Est-ce que (habiter en Belgique).',
        },
        'tokens': ['Est-ce', 'que', 'vous', 'habitez', 'en', 'Belgique', '?'],
        'distractors': ['à', 'habite'],
    },
    {
        'level': 'a1',
        'rule': 'Il y a (There is / are)',
        'prompt': {
            'ru': 'Рядом с вокзалом есть хороший ресторан.',
            'uk': 'Поруч із вокзалом є хороший ресторан.',
            'en': 'There is a good restaurant near the station.',
            'fr': 'Structure « il y a » près de la gare.',
        },
        'tokens': ['Il', 'y', 'a', 'un', 'bon', 'restaurant', 'ici'],
        'distractors': ['est', 'une'],
    },
    # --- A2 ---
    {
        'level': 'a2',
        'rule': 'Passé Composé with ÊTRE (agreement)',
        'prompt': {
            'ru': 'Вчера она приехала в Гент поездом.',
            'uk': 'Вчора вона приїхала до Гента поїздом.',
            'en': 'Yesterday she arrived in Ghent by train.',
            'fr': 'Passé composé avec être (arriver, elle).',
        },
        'tokens': ['Hier', 'elle', 'est', 'arrivée', 'à', 'Gand'],
        'distractors': ['a', 'arrivé'],
    },
    {
        'level': 'a2',
        'rule': 'Pronoun EN (quantity)',
        'prompt': {
            'ru': 'У меня их три (замена с EN).',
            'uk': 'У мене їх три (заміна з EN).',
            'en': 'I have three of them (using EN).',
            'fr': 'Remplacer une quantité avec le pronom EN.',
        },
        'tokens': ["J'", 'en', 'ai', 'trois'],
        'distractors': ['y', 'les'],
    },
    {
        'level': 'a2',
        'rule': 'Pronoun Y (place)',
        'prompt': {
            'ru': 'Я туда езжу каждые выходные.',
            'uk': 'Я туди їжджу щовихідних.',
            'en': 'I go there every weekend.',
            'fr': 'Remplacer un lieu avec le pronom Y.',
        },
        'tokens': ["J'", 'y', 'vais', 'chaque', 'week-end'],
        'distractors': ['en', 'va'],
    },
    {
        'level': 'a2',
        'rule': 'Duration marker DEPUIS',
        'prompt': {
            'ru': 'Я учу французский уже шесть месяцев.',
            'uk': 'Я вчу французьку вже шість місяців.',
            'en': 'I have been studying French for six months.',
            'fr': 'Exprimer une durée continue avec DEPUIS.',
        },
        'tokens': ["J'", 'étudie', 'le', 'français', 'depuis', 'six', 'mois'],
        'distractors': ['pendant', 'dans'],
    },
    {
        'level': 'a2',
        'rule': 'Complex negation (ne... jamais)',
        'prompt': {
            'ru': 'Он никогда не пьёт кофе вечером.',
            'uk': 'Він ніколи не п’є каву ввечері.',
            'en': 'He never drinks coffee in the evening.',
            'fr': 'Négation complexe avec ne... jamais.',
        },
        'tokens': ['Il', 'ne', 'boit', 'jamais', 'de', 'café'],
        'distractors': ['pas', 'du'],
    },
    {
        'level': 'a2',
        'rule': 'Comparative (meilleur)',
        'prompt': {
            'ru': 'Бельгийский шоколад лучше.',
            'uk': 'Бельгійський шоколад кращий.',
            'en': 'Belgian chocolate is better.',
            'fr': 'Comparatif irrégulier de bon (meilleur).',
        },
        'tokens': ['Le', 'chocolat', 'belge', 'est', 'meilleur'],
        'distractors': ['plus', 'bon'],
    },
    # --- B1 ---
    {
        'level': 'b1',
        'rule': 'Subjonctif (il faut que + faire)',
        'prompt': {
            'ru': 'Нужно, чтобы ты сделал это сегодня.',
            'uk': 'Потрібно, щоб ти зробив це сьогодні.',
            'en': 'You must do it today (Subjonctif).',
            'fr': 'Subjonctif présent du verbe faire (tu).',
        },
        'tokens': ['Il', 'faut', 'que', 'tu', 'fasses', 'cela', "aujourd'hui"],
        'distractors': ['fais', 'feras'],
    },
    {
        'level': 'b1',
        'rule': 'Gérondif (en + -ant)',
        'prompt': {
            'ru': 'Он работает, слушая музыку.',
            'uk': 'Він працює, слухаючи музику.',
            'en': 'He works while listening to music.',
            'fr': 'Simultanéité avec le gérondif (en + -ant).',
        },
        'tokens': ['Il', 'travaille', 'en', 'écoutant', 'de', 'la', 'musique'],
        'distractors': ['écouté', 'pour'],
    },
    {
        'level': 'b1',
        'rule': 'Concession (bien que + Subjonctif)',
        'prompt': {
            'ru': 'Хотя идёт дождь, мы выходим на прогулку.',
            'uk': 'Хоча йде дощ, ми виходимо на прогулянку.',
            'en': 'Although it is raining, we are going out.',
            'fr': 'Concession avec Bien que + subjonctif.',
        },
        'tokens': ['Bien', "qu'", 'il', 'pleuve', 'nous', 'sortons'],
        'distractors': ['pleut', 'malgré'],
    },
    {
        'level': 'b1',
        'rule': 'Relative pronoun DONT (parler de)',
        'prompt': {
            'ru': 'Вот книга, о которой я тебе говорил.',
            'uk': 'Ось книга, про яку я тобі говорив.',
            'en': 'Here is the book I told you about.',
            'fr': 'Pronom relatif DONT (parler de).',
        },
        'tokens': ['Voici', 'le', 'livre', 'dont', 'je', 'parle'],
        'distractors': ['que', 'qui'],
    },
]


def sentence_builder(request):
    active_lang = (getattr(request, 'LANGUAGE_CODE', None) or 'uk').split('-')[0]
    if active_lang not in ('ru', 'uk', 'en', 'fr'):
        active_lang = 'uk'

    lvl = (request.GET.get('level') or 'all').lower()
    if lvl not in ('all', 'a1', 'a2', 'b1'):
        lvl = 'all'

    is_pro = bool(request.user.is_authenticated and getattr(request.user, 'is_pro', False))
    pro_locked = lvl == 'b1' and not is_pro

    items = [s for s in SENTENCE_BANK if (lvl == 'all' and (is_pro or s['level'] != 'b1')) or s['level'] == lvl]
    rng = random.Random()
    rng.shuffle(items)

    drill = []
    for s in items[:8]:
        chips = list(s['tokens']) + list(s.get('distractors', []))
        rng.shuffle(chips)
        target_sentence = ' '.join(s['tokens']).replace("' ", "'").replace(' ?', '?')
        drill.append({
            'level': s['level'].upper(),
            'rule': s['rule'],
            'prompt': s['prompt'].get(active_lang, s['prompt']['en']),
            'tokens': s['tokens'],
            'chips': chips,
            'target': target_sentence,
        })

    return render(request, 'core/sentence_builder.html', {
        'active_level': lvl,
        'pro_locked': pro_locked,
        'is_pro': is_pro,
        'drill': drill,
    })


@require_POST
def sentence_complete_api(request):
    if not request.user.is_authenticated:
        return JsonResponse({'ok': True, 'authenticated': False, 'xp': 0, 'streak': 0})
    try:
        payload = json.loads(request.body.decode('utf-8') or '{}')
    except (ValueError, UnicodeDecodeError):
        payload = {}
    score = int(payload.get('score', 0) or 0)
    xp_gain = 20 if score >= 6 else 10
    stats, _ = UserLearningStats.objects.get_or_create(user=request.user)
    stats.record_activity(xp_gain=xp_gain)
    return JsonResponse({
        'ok': True,
        'authenticated': True,
        'xp': stats.xp,
        'streak': stats.streak,
        'xp_gained': xp_gain,
    })
