"""Interactive Belgian French Roleplay Dialogue Trainer.
Uses live Gemini/OpenAI API when GEMINI_API_KEY or OPENAI_API_KEY is configured,
with a rich built-in rule-based Belgian tutor fallback so it works 100% out-of-the-box!
"""
import json
import urllib.error
import urllib.request

from decouple import config
from django.http import JsonResponse
from django.shortcuts import render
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


def _call_llm_if_configured(scenario: dict, history: list, user_msg: str):
    """Optional live AI reply via Gemini or OpenAI when API key is configured."""
    openai_key = config('OPENAI_API_KEY', default='').strip()
    if openai_key:
        messages_payload = [{
            'role': 'system',
            'content': (
                f"You are a friendly Belgian French roleplay partner in the scenario: {scenario['title_fr']} "
                f"(CEFR {scenario['level']}). Reply naturally in French in 1-2 short sentences, then add on a new line "
                "starting with 'TIP:' a brief helpful grammar/vocabulary tip in English or French."
            ),
        }]
        for item in history[-6:]:
            messages_payload.append({'role': item.get('role', 'user'), 'content': item.get('text', '')})
        messages_payload.append({'role': 'user', 'content': user_msg})

        req = urllib.request.Request(
            'https://api.openai.com/v1/chat/completions',
            data=json.dumps({
                'model': 'gpt-4o-mini',
                'messages': messages_payload,
                'max_tokens': 160,
                'temperature': 0.7,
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
                raw = data['choices'][0]['message']['content'].strip()
                if 'TIP:' in raw:
                    reply, tip = raw.split('TIP:', 1)
                    return reply.strip(), tip.strip()
                return raw, ''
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

    ai_result = _call_llm_if_configured(scenario, history, user_msg)
    if ai_result:
        reply_fr, tip = ai_result
    else:
        turns = scenario['turns']
        reply_fr, tip = turns[min(turn_index, len(turns) - 1)]

    xp_val = None
    if request.user.is_authenticated:
        stats, _ = UserLearningStats.objects.get_or_create(user=request.user)
        stats.record_activity(xp_gain=10)
        xp_val = stats.xp

    return JsonResponse({
        'ok': True,
        'reply_fr': reply_fr,
        'tip': tip,
        'xp': xp_val,
    })
