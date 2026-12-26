"""Interactive Belgian French Roleplay Dialogue Trainer.
Uses live Gemini/OpenAI API when GEMINI_API_KEY or OPENAI_API_KEY is configured,
with a rich built-in rule-based Belgian tutor fallback so it works 100% out-of-the-box!
"""
import json
import re
import urllib.error
import urllib.request

from decouple import config
from django.http import JsonResponse
from django.shortcuts import render
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST

from apps.users.models import UserLearningStats

SCENARIOS = {
    'boulangerie': {
        'id': 'boulangerie',
        'emoji': '🥐',
        'level': 'A1',
        'title_ru': 'В бельгийской пекарне',
        'title_uk': 'У бельгійській пекарні',
        'title_en': 'At a Belgian Bakery',
        'title_fr': 'À la boulangerie belge',
        'opening': "Bonjour ! Bienvenue à la boulangerie. Qu'est-ce que je peux vous servir aujourd'hui ?",
        'hints': [
            "Bonjour ! Je voudrais une baguette et deux croissants, s'il vous plaît.",
            "C'est combien, s'il vous plaît ?",
            "Je peux payer par Bancontact ?",
        ],
        'turns': [
            ("Très bien ! Une baguette bien cuite et deux croissants. Vous désirez autre chose ? Une couque au chocolat peut-être ? 🇧🇪", "Отлично! В Бельгии шоколадную булочку часто называют «une couque au chocolat»."),
            ("Cela fait 4 euros 80, s'il vous plaît. Vous payez par Bancontact ou en espèces ?", "Обратите внимание: вежливый вопрос «Je peux payer par Bancontact ?» идеален в Бельгии."),
            ("Parfait, merci beaucoup ! Voici votre commande. Bonne journée et à bientôt !", "Молодец! Диалог в пекарне успешно завершён (+10 XP)."),
        ],
    },
    'commune': {
        'id': 'commune',
        'emoji': '🏛️',
        'level': 'A2',
        'title_ru': 'В коммуне Брюсселя',
        'title_uk': 'У комуні Брюсселя',
        'title_en': 'At the Brussels Commune',
        'title_fr': 'À la commune de Bruxelles',
        'opening': "Bonjour ! Vous avez rendez-vous pour quelle démarche aujourd'hui ?",
        'hints': [
            "Bonjour, je viens pour m'inscrire à la commune.",
            "J'ai mon passeport et mon contrat de bail.",
            "Quand est-ce que l'agent de quartier va passer ?",
        ],
        'turns': [
            ("Très bien ! Pour l'inscription au registre, avez-vous votre passeport et votre contrat de bail ?", "Совет: договор аренды в Бельгии называется «le contrat de bail»."),
            ("Parfait, votre dossier est complet. L'agent de quartier passera vérifier votre adresse dans deux semaines.", "Важно: в Бельгии после регистрации адрес проверяет «l'agent de quartier» (участковый)."),
            ("Vous recevrez un e-mail dès que votre carte de séjour sera prête. Bonne journée !", "Отлично! Вы уверенно прошли диалог в коммуне!"),
        ],
    },
    'medecin': {
        'id': 'medecin',
        'emoji': '🏥',
        'level': 'A2',
        'title_ru': 'У врача в Бельгии',
        'title_uk': 'У лікаря в Бельгії',
        'title_en': 'At the Doctor in Belgium',
        'title_fr': 'Chez le médecin en Belgique',
        'opening': "Bonjour, asseyez-vous je vous prie. Qu'est-ce qui vous amène aujourd'hui ?",
        'hints': [
            "Bonjour docteur, j'ai mal à la gorge et de la fièvre depuis deux jours.",
            "Est-ce que je dois prendre des médicaments ?",
            "Pouvez-vous me donner une attestation pour la mutuelle ?",
        ],
        'turns': [
            ("Je vois. Depuis combien de temps avez-vous ces symptômes ? Est-ce que vous toussez aussi ?", "Отличная конструкция: «j'ai mal à la gorge depuis deux jours» (depuis + Présent!)."),
            ("C'est un petit rhume viral. Je vais vous prescrire du paracétamol et du repos pendant 3 jours.", "Полезно: «une ordonnance» — рецепт, «la mutuelle» — бельгийская медстраховка."),
            ("Voici votre ordonnance et l'attestation de soins pour votre mutuelle. Bon rétablissement !", "Супер! Вы отлично справились с визитом к врачу."),
        ],
    },
    'entretien': {
        'id': 'entretien',
        'emoji': '💼',
        'level': 'B1',
        'title_ru': 'Собеседование в Брюсселе',
        'title_uk': 'Співбесіда в Брюсселі',
        'title_en': 'Job Interview in Brussels',
        'title_fr': "Entretien d'embauche à Bruxelles",
        'opening': "Bonjour et merci d'être venu(e). Pouvez-vous vous présenter brièvement et parler de votre expérience ?",
        'hints': [
            "Bonjour ! J'ai trois ans d'expérience et je suis très motivé(e) par ce poste.",
            "Mes points forts sont l'organisation, l'autonomie et le travail en équipe.",
            "Est-ce que le poste propose du télétravail et des chèques-repas ?",
        ],
        'turns': [
            ("Très intéressant ! Quels sont vos principaux points forts pour ce poste ?", "Хорошо! На собеседовании ценится структура: опыт → сильные стороны → мотивация."),
            ("C'est exactement ce que nous recherchons. Avez-vous des questions sur le contrat ou les conditions de travail ?", "Смело спрашивайте про CDI, télétravail и chèques-repas!"),
            ("Oui, c'est un CDI avec 2 jours de télétravail et des chèques-repas. Nous reviendrons vers vous cette semaine. Merci !", "Блестяще! Вы прошли собеседование уровня B1!"),
        ],
    },
}


def _analyze_french_grammar(user_msg: str) -> tuple[str, str]:
    """Rule-based French grammar checker for instant, zero-cost error feedback."""
    text = (user_msg or '').strip()
    if not text:
        return '', ''

    rules = [
        (
            r'\bje\s+suis\s+(\d+)\s+ans\b',
            lambda m: re.sub(r'\bje\s+suis\s+(\d+)\s+ans\b', r"J'ai \1 ans", text, flags=re.I),
            _('Возраст во французском выражается глаголом avoir: «J’ai ... ans», а не «Je suis».'),
        ),
        (
            r'\bje\s+suis\s+(faim|soif|froid|chaud|peur|mal)\b',
            lambda m: re.sub(r'\bje\s+suis\s+(faim|soif|froid|chaud|peur|mal)\b', r"J'ai \1", text, flags=re.I),
            _('С ощущениями (faim, soif, froid, chaud, mal) используется глагол avoir: «J’ai ...».'),
        ),
        (
            r'\bà\s+le\b',
            lambda m: re.sub(r'\bà\s+le\b', 'au', text, flags=re.I),
            _('Слитный артикль: «à + le» всегда сливается в «au».'),
        ),
        (
            r'\bà\s+les\b',
            lambda m: re.sub(r'\bà\s+les\b', 'aux', text, flags=re.I),
            _('Слитный артикль: «à + les» всегда сливается в «aux».'),
        ),
        (
            r'\bde\s+le\b',
            lambda m: re.sub(r'\bde\s+le\b', 'du', text, flags=re.I),
            _('Слитный артикль: «de + le» всегда сливается в «du».'),
        ),
        (
            r'\bde\s+les\b',
            lambda m: re.sub(r'\bde\s+les\b', 'des', text, flags=re.I),
            _('Слитный артикль: «de + les» всегда сливается в «des».'),
        ),
        (
            r"\bj['’]ai\s+(allé|allée|venu|venue|arrivé|arrivée|parti|partie|resté|restée)\b",
            lambda m: re.sub(r"\bj['’]ai\s+", 'Je suis ', text, count=1, flags=re.I),
            _('Глаголы движения (aller, venir, arriver, partir, rester) в Passé Composé спрягаются с être.'),
        ),
        (
            r'\bje\s+(ai|habite|aime|arrive|écoute|étudie)\b',
            lambda m: re.sub(r'\bje\s+(ai|habite|aime|arrive|écoute|étudie)\b', r"J'\1", text, flags=re.I),
            _('Элизия: перед гласной или немой h местоимение «je» сокращается до «j’».'),
        ),
        (
            r'\bje\s+veux\b',
            lambda m: re.sub(r'\bje\s+veux\b', 'Je voudrais', text, flags=re.I),
            _('В магазине, кафе или учреждении вежливее использовать Conditionnel: «Je voudrais...».'),
        ),
        (
            r'\b(en|à)\s+le\s+(Belgique|France|Ukraine)\b|\bà\s+(Belgique|France|Ukraine)\b',
            lambda m: re.sub(r'\b(à\s+le|en\s+le|à)\s+(Belgique|France|Ukraine)\b', r'en \2', text, flags=re.I),
            _('Перед странами женского рода (Belgique, France, Ukraine) используется предлог «en».'),
        ),
        (
            r'\bsil\s+vous\s+plait\b',
            lambda m: re.sub(r'\bsil\s+vous\s+plait\b', "s'il vous plaît", text, flags=re.I),
            _('Обратите внимание на апостроф и аксан: «s’il vous plaît».'),
        ),
    ]

    for pattern, fixer, explanation in rules:
        m = re.search(pattern, text, flags=re.I)
        if m:
            return fixer(m), str(explanation)
    return '', ''


def _call_llm_if_configured(scenario: dict, history: list, user_msg: str, active_lang: str = 'ru'):
    """Optional live AI reply + grammar correction via OpenAI when API key is configured."""
    openai_key = config('OPENAI_API_KEY', default='').strip()
    if openai_key:
        lang_names = {'uk': 'Ukrainian', 'ru': 'Russian', 'en': 'English', 'fr': 'French'}
        explain_lang = lang_names.get(active_lang, 'English')
        messages_payload = [{
            'role': 'system',
            'content': (
                f"You are a friendly Belgian French tutor in scenario '{scenario['title_fr']}' (CEFR {scenario['level']}). "
                f"Respond ONLY with valid JSON: "
                f'{{"reply_fr": "1-2 short natural French sentences", '
                f'"correction": "corrected version of user message in French, or empty string if already correct", '
                f'"explanation": "brief explanation of grammar/spelling fix in {explain_lang}, or empty string if no error", '
                f'"tip": "one short helpful tip in {explain_lang}"}}.'
            ),
        }]
        for item in history[-6:]:
            messages_payload.append({'role': item.get('role', 'user'), 'content': item.get('text', '')})
        messages_payload.append({'role': 'user', 'content': user_msg})

        req = urllib.request.Request(
            'https://api.openai.com/v1/chat/completions',
            data=json.dumps({
                'model': 'gpt-4o-mini',
                'response_format': {'type': 'json_object'},
                'messages': messages_payload,
                'max_tokens': 240,
                'temperature': 0.5,
            }).encode('utf-8'),
            headers={
                'Authorization': f'Bearer {openai_key}',
                'Content-Type': 'application/json',
            },
            method='POST',
        )
        try:
            with urllib.request.urlopen(req, timeout=12) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                parsed = json.loads(data['choices'][0]['message']['content'].strip())
                return (
                    (parsed.get('reply_fr') or '').strip(),
                    (parsed.get('tip') or '').strip(),
                    (parsed.get('correction') or '').strip(),
                    (parsed.get('explanation') or '').strip(),
                )
        except Exception:
            return None
    return None


def dialogue_trainer(request):
    """Render the interactive Belgian French Roleplay Dialogue Trainer."""
    active_lang = (getattr(request, 'LANGUAGE_CODE', None) or 'uk').split('-')[0]
    if active_lang not in ('uk', 'ru', 'en', 'fr'):
        active_lang = 'uk'

    scenarios_list = []
    for sc in SCENARIOS.values():
        scenarios_list.append({
            'id': sc['id'],
            'emoji': sc['emoji'],
            'level': sc['level'],
            'title': sc.get(f'title_{active_lang}', sc['title_fr']),
            'opening': sc['opening'],
            'hints': sc['hints'],
        })

    return render(request, 'core/dialogue_trainer.html', {
        'scenarios_json': json.dumps(scenarios_list, ensure_ascii=False),
        'scenarios': scenarios_list,
    })


@require_POST
def dialogue_reply_api(request):
    """JSON endpoint generating a Belgian French roleplay response + tutor tip."""
    try:
        payload = json.loads(request.body.decode('utf-8') or '{}')
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    scenario_id = payload.get('scenario_id', 'boulangerie')
    user_msg = (payload.get('message') or '').strip()
    turn_index = max(int(payload.get('turn') or 0), 0)
    history = payload.get('history') or []

    scenario = SCENARIOS.get(scenario_id, SCENARIOS['boulangerie'])
    if not user_msg:
        return JsonResponse({'error': 'Empty message'}, status=400)

    active_lang = (getattr(request, 'LANGUAGE_CODE', None) or 'uk').split('-')[0]
    ai_result = _call_llm_if_configured(scenario, history, user_msg, active_lang=active_lang)
    if ai_result:
        reply_fr, tip, correction, explanation = ai_result
    else:
        turns = scenario['turns']
        reply_fr, tip = turns[min(turn_index, len(turns) - 1)]
        correction, explanation = _analyze_french_grammar(user_msg)

    xp_val = None
    if request.user.is_authenticated:
        stats, _created = UserLearningStats.objects.get_or_create(user=request.user)
        stats.record_activity(xp_gain=10)
        xp_val = stats.xp

    return JsonResponse({
        'ok': True,
        'reply_fr': reply_fr,
        'tip': tip,
        'correction': correction,
        'explanation': explanation,
        'xp': xp_val,
    })
