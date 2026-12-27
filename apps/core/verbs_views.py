"""Interactive French Verb Conjugation Trainer (/verbs-trainer/) with visual ending charts."""
import json
import random
from django.http import JsonResponse
from django.shortcuts import render
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST

from apps.users.models import UserLearningStats

PRONOUNS = ['je', 'tu', 'il/elle', 'nous', 'vous', 'ils/elles']

# 19 high-frequency French verbs across 5 essential CEFR A1-B1 tenses
VERBS_DATA = [
    {
        'inf': 'être', 'group': 'irr',
        'meaning': {'ru': 'быть', 'uk': 'бути', 'en': 'to be', 'fr': 'verbe d’état'},
        'present': ['suis', 'es', 'est', 'sommes', 'êtes', 'sont'],
        'passe_compose': ['ai été', 'as été', 'a été', 'avons été', 'avez été', 'ont été'],
        'imparfait': ['étais', 'étais', 'était', 'étions', 'étiez', 'étaient'],
        'futur': ['serai', 'seras', 'sera', 'serons', 'serez', 'seront'],
        'subjonctif': ['sois', 'sois', 'soit', 'soyons', 'soyez', 'soient'],
    },
    {
        'inf': 'avoir', 'group': 'irr',
        'meaning': {'ru': 'иметь', 'uk': 'мати', 'en': 'to have', 'fr': 'possession'},
        'present': ['ai', 'as', 'a', 'avons', 'avez', 'ont'],
        'passe_compose': ['ai eu', 'as eu', 'a eu', 'avons eu', 'avez eu', 'ont eu'],
        'imparfait': ['avais', 'avais', 'avait', 'avions', 'aviez', 'avaient'],
        'futur': ['aurai', 'auras', 'aura', 'aurons', 'aurez', 'auront'],
        'subjonctif': ['aie', 'aies', 'ait', 'ayons', 'ayez', 'aient'],
    },
    {
        'inf': 'aller', 'group': 'irr',
        'meaning': {'ru': 'идти / ехать', 'uk': 'йти / їхати', 'en': 'to go', 'fr': 'déplacement'},
        'present': ['vais', 'vas', 'va', 'allons', 'allez', 'vont'],
        'passe_compose': ['suis allé', 'es allé', 'est allé', 'sommes allés', 'êtes allés', 'sont allés'],
        'imparfait': ['allais', 'allais', 'allait', 'allions', 'alliez', 'allaient'],
        'futur': ['irai', 'iras', 'ira', 'irons', 'irez', 'iront'],
        'subjonctif': ['aille', 'ailles', 'aille', 'allions', 'alliez', 'aillent'],
    },
    {
        'inf': 'faire', 'group': 'irr',
        'meaning': {'ru': 'делать', 'uk': 'робити', 'en': 'to do / make', 'fr': 'action'},
        'present': ['fais', 'fais', 'fait', 'faisons', 'faites', 'font'],
        'passe_compose': ['ai fait', 'as fait', 'a fait', 'avons fait', 'avez fait', 'ont fait'],
        'imparfait': ['faisais', 'faisais', 'faisait', 'faisions', 'faisiez', 'faisaient'],
        'futur': ['ferai', 'feras', 'fera', 'ferons', 'ferez', 'feront'],
        'subjonctif': ['fasse', 'fasses', 'fasse', 'fassions', 'fassiez', 'fassent'],
    },
    {
        'inf': 'pouvoir', 'group': 'irr',
        'meaning': {'ru': 'мочь', 'uk': 'могти', 'en': 'can / to be able', 'fr': 'possibilité'},
        'present': ['peux', 'peux', 'peut', 'pouvons', 'pouvez', 'peuvent'],
        'passe_compose': ['ai pu', 'as pu', 'a pu', 'avons pu', 'avez pu', 'ont pu'],
        'imparfait': ['pouvais', 'pouvais', 'pouvait', 'pouvions', 'pouviez', 'pouvaient'],
        'futur': ['pourrai', 'pourras', 'pourra', 'pourrons', 'pourrez', 'pourront'],
        'subjonctif': ['puisse', 'puisses', 'puisse', 'puissions', 'puissiez', 'puissent'],
    },
    {
        'inf': 'vouloir', 'group': 'irr',
        'meaning': {'ru': 'хотеть', 'uk': 'хотіти', 'en': 'to want', 'fr': 'volonté'},
        'present': ['veux', 'veux', 'veut', 'voulons', 'voulez', 'veulent'],
        'passe_compose': ['ai voulu', 'as voulu', 'a voulu', 'avons voulu', 'avez voulu', 'ont voulu'],
        'imparfait': ['voulais', 'voulais', 'voulait', 'voulions', 'vouliez', 'voulaient'],
        'futur': ['voudrai', 'voudras', 'voudra', 'voudrons', 'voudrez', 'voudront'],
        'subjonctif': ['veuille', 'veuilles', 'veuille', 'voulions', 'vouliez', 'veuillent'],
    },
    {
        'inf': 'devoir', 'group': 'irr',
        'meaning': {'ru': 'быть должным', 'uk': 'мусити', 'en': 'must / to have to', 'fr': 'obligation'},
        'present': ['dois', 'dois', 'doit', 'devons', 'devez', 'doivent'],
        'passe_compose': ['ai dû', 'as dû', 'a dû', 'avons dû', 'avez dû', 'ont dû'],
        'imparfait': ['devais', 'devais', 'devait', 'devions', 'deviez', 'devaient'],
        'futur': ['devrai', 'devras', 'devra', 'devrons', 'devrez', 'devront'],
        'subjonctif': ['doive', 'doives', 'doive', 'devions', 'deviez', 'doivent'],
    },
    {
        'inf': 'prendre', 'group': 'irr',
        'meaning': {'ru': 'брать', 'uk': 'брати', 'en': 'to take', 'fr': 'saisir / choisir'},
        'present': ['prends', 'prends', 'prend', 'prenons', 'prenez', 'prennent'],
        'passe_compose': ['ai pris', 'as pris', 'a pris', 'avons pris', 'avez pris', 'ont pris'],
        'imparfait': ['prenais', 'prenais', 'prenait', 'prenions', 'preniez', 'prenaient'],
        'futur': ['prendrai', 'prendras', 'prendra', 'prendrons', 'prendrez', 'prendront'],
        'subjonctif': ['prenne', 'prennes', 'prenne', 'prenions', 'preniez', 'prennent'],
    },
    {
        'inf': 'venir', 'group': 'irr',
        'meaning': {'ru': 'приходить', 'uk': 'приходити', 'en': 'to come', 'fr': 'arrivée'},
        'present': ['viens', 'viens', 'vient', 'venons', 'venez', 'viennent'],
        'passe_compose': ['suis venu', 'es venu', 'est venu', 'sommes venus', 'êtes venus', 'sont venus'],
        'imparfait': ['venais', 'venais', 'venait', 'venions', 'veniez', 'venaient'],
        'futur': ['viendrai', 'viendras', 'viendra', 'viendrons', 'viendrez', 'viendront'],
        'subjonctif': ['vienne', 'viennes', 'vienne', 'venions', 'veniez', 'viennent'],
    },
    {
        'inf': 'voir', 'group': 'irr',
        'meaning': {'ru': 'видеть', 'uk': 'бачити', 'en': 'to see', 'fr': 'regarder / percevoir'},
        'present': ['vois', 'vois', 'voit', 'voyons', 'voyez', 'voient'],
        'passe_compose': ['ai vu', 'as vu', 'a vu', 'avons vu', 'avez vu', 'ont vu'],
        'imparfait': ['voyais', 'voyais', 'voyait', 'voyions', 'voyiez', 'voyaient'],
        'futur': ['verrai', 'verras', 'verra', 'verrons', 'verrez', 'verront'],
        'subjonctif': ['voie', 'voies', 'voie', 'voyions', 'voyiez', 'voient'],
    },
    {
        'inf': 'savoir', 'group': 'irr',
        'meaning': {'ru': 'знать / уметь', 'uk': 'знати / вміти', 'en': 'to know', 'fr': 'connaissance'},
        'present': ['sais', 'sais', 'sait', 'savons', 'savez', 'savent'],
        'passe_compose': ['ai su', 'as su', 'a su', 'avons su', 'avez su', 'ont su'],
        'imparfait': ['savais', 'savais', 'savait', 'savions', 'saviez', 'savaient'],
        'futur': ['saurai', 'sauras', 'saura', 'saurons', 'saurez', 'sauront'],
        'subjonctif': ['sache', 'saches', 'sache', 'sachions', 'sachiez', 'sachent'],
    },
    {
        'inf': 'parler', 'group': 'er',
        'meaning': {'ru': 'говорить', 'uk': 'говорити', 'en': 'to speak', 'fr': '1er groupe (-er)'},
        'present': ['parle', 'parles', 'parle', 'parlons', 'parlez', 'parlent'],
        'passe_compose': ['ai parlé', 'as parlé', 'a parlé', 'avons parlé', 'avez parlé', 'ont parlé'],
        'imparfait': ['parlais', 'parlais', 'parlait', 'parlions', 'parliez', 'parlaient'],
        'futur': ['parlerai', 'parleras', 'parlera', 'parlerons', 'parlerez', 'parleront'],
        'subjonctif': ['parle', 'parles', 'parle', 'parlions', 'parliez', 'parlent'],
    },
    {
        'inf': 'finir', 'group': 'ir',
        'meaning': {'ru': 'заканчивать', 'uk': 'закінчувати', 'en': 'to finish', 'fr': '2e groupe (-ir)'},
        'present': ['finis', 'finis', 'finit', 'finissons', 'finissez', 'finissent'],
        'passe_compose': ['ai fini', 'as fini', 'a fini', 'avons fini', 'avez fini', 'ont fini'],
        'imparfait': ['finissais', 'finissais', 'finissait', 'finissions', 'finissiez', 'finissaient'],
        'futur': ['finirai', 'finiras', 'finira', 'finirons', 'finirez', 'finiront'],
        'subjonctif': ['finisse', 'finisses', 'finisse', 'finissions', 'finissiez', 'finissent'],
    },
    {
        'inf': 'dire', 'group': 'irr',
        'meaning': {'ru': 'сказать', 'uk': 'сказати', 'en': 'to say / tell', 'fr': 'exprimer'},
        'present': ['dis', 'dis', 'dit', 'disons', 'dites', 'disent'],
        'passe_compose': ['ai dit', 'as dit', 'a dit', 'avons dit', 'avez dit', 'ont dit'],
        'imparfait': ['disais', 'disais', 'disait', 'disions', 'disiez', 'disaient'],
        'futur': ['dirai', 'diras', 'dira', 'dirons', 'direz', 'diront'],
        'subjonctif': ['dise', 'dises', 'dise', 'disions', 'disiez', 'disent'],
    },
    {
        'inf': 'mettre', 'group': 'irr',
        'meaning': {'ru': 'класть / надевать', 'uk': 'класти / надягати', 'en': 'to put / wear', 'fr': 'placer'},
        'present': ['mets', 'mets', 'met', 'mettons', 'mettez', 'mettent'],
        'passe_compose': ['ai mis', 'as mis', 'a mis', 'avons mis', 'avez mis', 'ont mis'],
        'imparfait': ['mettais', 'mettais', 'mettait', 'mettions', 'mettiez', 'mettaient'],
        'futur': ['mettrai', 'mettras', 'mettra', 'mettrons', 'mettrez', 'mettront'],
        'subjonctif': ['mette', 'mettes', 'mette', 'mettions', 'mettiez', 'mettent'],
    },
    {
        'inf': 'boire', 'group': 'irr',
        'meaning': {'ru': 'пить', 'uk': 'пити', 'en': 'to drink', 'fr': 'consommer un liquide'},
        'present': ['bois', 'bois', 'boit', 'buvons', 'buvez', 'boivent'],
        'passe_compose': ['ai bu', 'as bu', 'a bu', 'avons bu', 'avez bu', 'ont bu'],
        'imparfait': ['buvais', 'buvais', 'buvait', 'buvions', 'buviez', 'buvaient'],
        'futur': ['boirai', 'boiras', 'boira', 'boirons', 'boirez', 'boiront'],
        'subjonctif': ['boive', 'boives', 'boive', 'buvions', 'buviez', 'boivent'],
    },
    {
        'inf': 'partir', 'group': 'irr',
        'meaning': {'ru': 'уезжать / уходить', 'uk': 'їхати / йти геть', 'en': 'to leave', 'fr': 'départ'},
        'present': ['pars', 'pars', 'part', 'partons', 'partez', 'partent'],
        'passe_compose': ['suis parti', 'es parti', 'est parti', 'sommes partis', 'êtes partis', 'sont partis'],
        'imparfait': ['partais', 'partais', 'partait', 'partions', 'partiez', 'partaient'],
        'futur': ['partirai', 'partiras', 'partira', 'partirons', 'partirez', 'partiront'],
        'subjonctif': ['parte', 'partes', 'parte', 'partions', 'partiez', 'partent'],
    },
    {
        'inf': 'écrire', 'group': 'irr',
        'meaning': {'ru': 'писать', 'uk': 'писати', 'en': 'to write', 'fr': 'rédiger'},
        'present': ['écris', 'écris', 'écrit', 'écrivons', 'écrivez', 'écrivent'],
        'passe_compose': ['ai écrit', 'as écrit', 'a écrit', 'avons écrit', 'avez écrit', 'ont écrit'],
        'imparfait': ['écrivais', 'écrivais', 'écrivait', 'écrivions', 'écriviez', 'écrivaient'],
        'futur': ['écrirai', 'écriras', 'écrira', 'écrirons', 'écrirez', 'écriront'],
        'subjonctif': ['écrive', 'écrives', 'écrive', 'écrivions', 'écriviez', 'écrivent'],
    },
    {
        'inf': 'lire', 'group': 'irr',
        'meaning': {'ru': 'читать', 'uk': 'читати', 'en': 'to read', 'fr': 'parcourir un texte'},
        'present': ['lis', 'lis', 'lit', 'lisons', 'lisez', 'lisent'],
        'passe_compose': ['ai lu', 'as lu', 'a lu', 'avons lu', 'avez lu', 'ont lu'],
        'imparfait': ['lisais', 'lisais', 'lisait', 'lisions', 'lisiez', 'lisaient'],
        'futur': ['lirai', 'liras', 'lira', 'lirons', 'lirez', 'liront'],
        'subjonctif': ['lise', 'lises', 'lise', 'lisions', 'lisiez', 'lisent'],
    },
]

TENSES = [
    ('present', 'Présent', 'A1', False),
    ('passe_compose', 'Passé Composé', 'A2', False),
    ('imparfait', 'Imparfait', 'A2', False),
    ('futur', 'Futur Simple', 'A2', False),
    ('subjonctif', 'Subjonctif', 'B1', True),
]


def _build_tense_guide(tense: str) -> dict:
    """Return structured, visual conjugation rule data for the active tense."""
    if tense == 'present':
        return {
            'formula_left': _('Основа глагола'),
            'formula_right': _('Личное окончание'),
            'summary': _('Убираем окончание инфинитива (-er / -ir) и добавляем окончание лица. Окончания -e, -es, -ent не читаются!'),
            'rows': [
                ('je', '-e', '-is', '-s / -x', 'parl', 'e', True),
                ('tu', '-es', '-is', '-s / -x', 'parl', 'es', True),
                ('il / elle', '-e', '-it', '-t / -d', 'parl', 'e', True),
                ('nous', '-ons', '-issons', '-ons', 'parl', 'ons', False),
                ('vous', '-ez', '-issez', '-ez', 'parl', 'ez', False),
                ('ils / elles', '-ent', '-issent', '-ent', 'parl', 'ent', True),
            ],
            'cols': (_('1-я гр. (-ER)'), _('2-я гр. (-IR)'), _('3-я гр.')),
            'tip': _('Лайфхак: 4 формы из 6 у глаголов на -ER (je, tu, il/elle, ils/elles) звучат совершенно одинаково: [парль]!'),
        }
    if tense == 'passe_compose':
        return {
            'formula_left': _('avoir / être (в Présent)'),
            'formula_right': _('Participe Passé (-é / -i / -u)'),
            'summary': _('Прошедшее завершённое действие состоит из 2 частей: вспомогательного глагола + причастия.'),
            'rows': [
                ('j’ / je', 'ai', 'suis', 'parlé / allé', 'ai ', 'parlé', False),
                ('tu', 'as', 'es', 'parlé / allé', 'as ', 'parlé', False),
                ('il / elle', 'a', 'est', 'parlé / allé(e)', 'a ', 'parlé', False),
                ('nous', 'avons', 'sommes', 'parlé / allés', 'avons ', 'parlé', False),
                ('vous', 'avez', 'êtes', 'parlé / allés', 'avez ', 'parlé', False),
                ('ils / elles', 'ont', 'sont', 'parlé / allés', 'ont ', 'parlé', False),
            ],
            'cols': ('avoir (90%)', 'être (движение)', _('Пример')),
            'tip': _('С глаголом être (aller, venir, partir, arriver, rester...) причастие согласуется в роде и числе (+e, +s)!'),
        }
    if tense == 'imparfait':
        return {
            'formula_left': _('Основа NOUS (без -ons)'),
            'formula_right': '-ais / -ais / -ait / -ions / -iez / -aient',
            'summary': _('Самое регулярное время! Берём форму nous в Présent (parlons → parl-), убираем -ons и добавляем окончания.'),
            'rows': [
                ('je', '-ais', 'parlais', 'étais', 'parl', 'ais', False),
                ('tu', '-ais', 'parlais', 'étais', 'parl', 'ais', False),
                ('il / elle', '-ait', 'parlait', 'était', 'parl', 'ait', False),
                ('nous', '-ions', 'parlions', 'étions', 'parl', 'ions', False),
                ('vous', '-iez', 'parliez', 'étiez', 'parl', 'iez', False),
                ('ils / elles', '-aient', 'parlaient', 'étaient', 'parl', 'aient', False),
            ],
            'cols': (_('Окончание'), 'parler', 'être (исключ.)'),
            'tip': _('Единственное исключение во всём языке — глагол être (основа ét-). Окончания -ais, -ait, -aient звучат одинаково [э]!'),
        }
    if tense == 'futur':
        return {
            'formula_left': _('Инфинитив (или основа + r)'),
            'formula_right': '-ai / -as / -a / -ons / -ez / -ont',
            'summary': _('Берём целый инфинитив (parler, finir) и приклеиваем окончания глагола avoir!'),
            'rows': [
                ('je', '-ai', 'parlerai', 'serai / irai', 'parler', 'ai', False),
                ('tu', '-as', 'parleras', 'seras / iras', 'parler', 'as', False),
                ('il / elle', '-a', 'parlera', 'sera / ira', 'parler', 'a', False),
                ('nous', '-ons', 'parlerons', 'serons / irons', 'parler', 'ons', False),
                ('vous', '-ez', 'parlerez', 'serez / irez', 'parler', 'ez', False),
                ('ils / elles', '-ont', 'parleront', 'seront / iront', 'parler', 'ont', False),
            ],
            'cols': (_('Окончание'), 'parler', _('Неправильные')),
            'tip': _('Запомните 4 главных основы: être → ser-, avoir → aur-, aller → ir-, faire → fer- (+ всегда есть буква R!).'),
        }
    return {
        'formula_left': _('Основа ILS (без -ent)'),
        'formula_right': '-e / -es / -e / -ions / -iez / -ent',
        'summary': _('Используется после «il faut que», эмоций и сомнений. Берём форму ils в Présent (parlent → parl-) и добавляем окончания.'),
        'rows': [
            ('que je', '-e', 'parle', 'sois / fasse', 'parl', 'e', True),
            ('que tu', '-es', 'parles', 'sois / fasses', 'parl', 'es', True),
            ('qu’il / elle', '-e', 'parle', 'soit / fasse', 'parl', 'e', True),
            ('que nous', '-ions', 'parlions', 'soyons / fassions', 'parl', 'ions', False),
            ('que vous', '-iez', 'parliez', 'soyez / fassiez', 'parl', 'iez', False),
            ('qu’ils / elles', '-ent', 'parlent', 'soient / fassent', 'parl', 'ent', True),
        ],
        'cols': (_('Окончание'), 'parler', _('Исключения')),
        'tip': _('Для nous и vous формы совпадают с Imparfait (-ions / -iez). Главные исключения: être (sois), avoir (aie), faire (fasse), pouvoir (puisse).'),
    }


def _format_pronoun(pronoun: str, answer: str) -> str:
    if pronoun == 'je' and answer and answer[0].lower() in 'aeiouyhàâéèêëîïôùûü':
        return "j'"
    return pronoun


def verbs_trainer(request):
    active_lang = (getattr(request, 'LANGUAGE_CODE', None) or 'uk').split('-')[0]
    if active_lang not in ('uk', 'ru', 'en', 'fr'):
        active_lang = 'uk'

    requested_tense = (request.GET.get('tense') or 'present').lower()
    valid_tenses = {t[0] for t in TENSES}
    if requested_tense not in valid_tenses:
        requested_tense = 'present'

    is_pro = bool(request.user.is_authenticated and getattr(request.user, 'is_pro', False))
    pro_locked = requested_tense == 'subjonctif' and not is_pro
    effective_tense = 'present' if pro_locked else requested_tense

    pool = []
    for verb in VERBS_DATA:
        forms = verb[effective_tense]
        for idx, pronoun in enumerate(PRONOUNS):
            ans = forms[idx]
            disp_pronoun = _format_pronoun(pronoun, ans)
            full_phrase = (f"{disp_pronoun}{ans}" if disp_pronoun == "j'" else f"{disp_pronoun.split('/')[0]} {ans}")
            # Hint: show first 2 chars + length dots so learner can recall the ending
            hint_text = (ans[:2] + '…' + ans[-2:]) if len(ans) > 4 else (ans[0] + '…')
            pool.append({
                'inf': verb['inf'],
                'meaning': verb['meaning'].get(active_lang, verb['meaning']['en']),
                'pronoun': disp_pronoun,
                'answer': ans,
                'full': full_phrase,
                'hint': hint_text,
            })

    random.shuffle(pool)
    drill = pool[:10]
    guide = _build_tense_guide(effective_tense)

    verbs_directory = []
    for verb in VERBS_DATA:
        forms = verb[effective_tense]
        conj_rows = []
        for idx, pronoun in enumerate(PRONOUNS):
            ans = forms[idx]
            disp_pronoun = _format_pronoun(pronoun, ans)
            full_phrase = (f"{disp_pronoun}{ans}" if disp_pronoun == "j'" else f"{disp_pronoun.split('/')[0]} {ans}")
            conj_rows.append({
                'pronoun': disp_pronoun,
                'form': ans,
                'full': full_phrase,
            })
        verbs_directory.append({
            'inf': verb['inf'],
            'meaning': verb['meaning'].get(active_lang, verb['meaning']['en']),
            'group': verb['group'],
            'rows': conj_rows,
            'speak_all': ', '.join(r['full'] for r in conj_rows),
        })

    return render(request, 'core/verbs_trainer.html', {
        'tenses': TENSES,
        'active_tense': effective_tense,
        'pro_locked': pro_locked,
        'is_pro': is_pro,
        'drill': drill,
        'guide': guide,
        'verbs_directory': verbs_directory,
    })


@require_POST
def verbs_complete_api(request):
    if not request.user.is_authenticated:
        return JsonResponse({'ok': True, 'authenticated': False, 'xp': 0, 'streak': 0})

    try:
        payload = json.loads(request.body.decode('utf-8') or '{}')
    except (ValueError, UnicodeDecodeError):
        payload = {}

    score = int(payload.get('score', 0) or 0)
    xp_gain = 15 if score >= 8 else 10

    stats, _created = UserLearningStats.objects.get_or_create(user=request.user)
    stats.record_activity(xp_gain=xp_gain)
    return JsonResponse({
        'ok': True,
        'authenticated': True,
        'xp': stats.xp,
        'streak': stats.streak,
        'xp_gained': xp_gain,
    })
