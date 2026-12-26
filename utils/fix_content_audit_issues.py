"""Fix content & translation issues caught by full_content_audit.py."""
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learn_french.settings')

import django
django.setup()

from apps.lessons.models import Lesson
from apps.quizzes.models import Question, Choice

# 1. Fix untranslated / mixed-language quiz questions Q#24, Q#93, Q#94, Q#95
q_fixes = {
    24: {
        'fr': 'Quelle terminaison est généralement ajoutée à un adjectif au féminin ?',
    },
    93: {
        'en': 'What is a checking / current bank account called in French?',
        'fr': 'Comment appelle-t-on un compte bancaire courant en français ?',
    },
    94: {
        'uk': 'Як називається рекомендований юридичний лист у Бельгії?',
        'en': 'What is a registered legal letter called in Belgium?',
        'fr': 'Comment appelle-t-on une lettre juridique recommandée en Belgique ?',
    },
    95: {
        'en': 'How do you say “That’s all, thank you” to a shopkeeper?',
        'fr': 'Comment dit-on « That’s all, thank you » au commerçant ?',
    },
}

for qid, fields in q_fixes.items():
    q = Question.objects.filter(id=qid).first()
    if q:
        for k, v in fields.items():
            setattr(q, f'text_{k}', v)
        q.save(update_fields=[f'text_{k}' for k in fields])
        print(f'Fixed Q#{qid}')

# Also check if any choices on lesson-friterie / lesson-supermarket-be have Russian text in en/fr
for c in Choice.objects.select_related('question__lesson').filter(
    question__lesson__data_lesson_id__in=['lesson-friterie', 'lesson-supermarket-be']
):
    if 'Льежская' in (c.text_en or ''):
        c.text_en = 'Liège waffle (dense with pearl sugar) vs Brussels waffle (light and rectangular)'
        c.text_fr = 'Gaufre de Liège (dense au sucre perlé) vs Gaufre de Bruxelles (légère et rectangulaire)'
        c.save(update_fields=['text_en', 'text_fr'])
    if 'Возврат' in (c.text_en or ''):
        c.text_en = 'Deposit refund for returned glass bottles'
        c.text_fr = 'Consigne remboursée pour les bouteilles en verre rapportées'
        c.save(update_fields=['text_en', 'text_fr'])

# 2. Expand stub EN/FR lesson bodies for lesson-pronouns-y-en and lesson-aller
y_en = Lesson.objects.filter(data_lesson_id='lesson-pronouns-y-en').first()
if y_en:
    y_en.content_html_en = (
        '<h2>Pronouns Y and EN (Places &amp; Quantities)</h2>'
        '<p>French uses <strong>Y</strong> and <strong>EN</strong> to avoid repeating places, things introduced by <em>à</em> or <em>de</em>, and quantities.</p>'
        '<h3>1. The Pronoun Y (“there / about it”)</h3>'
        '<ul>'
        '<li>Replaces a <strong>place</strong> (introduced by <em>à, en, dans, sur, chez</em>): <em>Je vais à Bruges → J’<strong>y</strong> vais.</em></li>'
        '<li>Replaces <strong>à + thing/idea</strong>: <em>Tu penses à ton examen ? — Oui, j’<strong>y</strong> pense.</em></li>'
        '</ul>'
        '<h3>2. The Pronoun EN (“some / of it / from there”)</h3>'
        '<ul>'
        '<li>Replaces <strong>du, de la, de l’, des</strong> or a quantity: <em>Tu bois du café ? — Oui, j’<strong>en</strong> bois.</em></li>'
        '<li>With numbers, keep the number at the end: <em>Vous avez des enfants ? — Oui, j’<strong>en</strong> ai deux.</em></li>'
        '<li>Replaces <strong>de + thing/topic</strong>: <em>Nous parlons de ce projet → Nous <strong>en</strong> parlons.</em></li>'
        '</ul>'
    )
    y_en.content_html_fr = (
        '<h2>Les pronoms Y et EN</h2>'
        '<p>Les pronoms <strong>Y</strong> et <strong>EN</strong> permettent d’éviter les répétitions de lieux, de quantités et de compléments introduits par <em>à</em> ou <em>de</em>.</p>'
        '<h3>1. Le pronom Y</h3>'
        '<ul>'
        '<li>Remplace un <strong>lieu</strong> (<em>à, en, dans, sur, chez</em>) : <em>Je vais à Bruges → J’<strong>y</strong> vais.</em></li>'
        '<li>Remplace <strong>à + chose / idée</strong> : <em>Tu penses à ton examen ? — Oui, j’<strong>y</strong> pense.</em></li>'
        '</ul>'
        '<h3>2. Le pronom EN</h3>'
        '<ul>'
        '<li>Remplace un partitif (<em>du, de la, des</em>) ou une quantité : <em>Tu bois du café ? — Oui, j’<strong>en</strong> bois.</em></li>'
        '<li>Avec un nombre, on répète le nombre : <em>J’<strong>en</strong> ai deux.</em></li>'
        '<li>Remplace <strong>de + chose / sujet</strong> : <em>Nous parlons de ce projet → Nous <strong>en</strong> parlons.</em></li>'
        '</ul>'
    )
    y_en.save(update_fields=['content_html_en', 'content_html_fr'])
    print('Expanded EN/FR for lesson-pronouns-y-en')

aller = Lesson.objects.filter(data_lesson_id='lesson-aller').first()
if aller:
    aller.content_html_en = (
        '<h2>The Verb ALLER (To Go) &amp; Near Future</h2>'
        '<p><strong>Aller</strong> is an essential irregular verb used for movement, asking how someone is, and forming the near future (<em>Futur Proche</em>).</p>'
        '<h3>Present Tense Conjugation</h3>'
        '<ul>'
        '<li><strong>Je vais</strong> (I go) — <em>Je vais à la gare.</em></li>'
        '<li><strong>Tu vas</strong> (You go) — <em>Tu vas où ?</em></li>'
        '<li><strong>Il / Elle / On va</strong> (He/She goes) — <em>Il va au travail.</em></li>'
        '<li><strong>Nous allons</strong> (We go) — <em>Nous allons à Gand samedi.</em></li>'
        '<li><strong>Vous allez</strong> (You go) — <em>Vous allez bien ?</em></li>'
        '<li><strong>Ils / Elles vont</strong> (They go) — <em>Ils vont au cinéma ce soir.</em></li>'
        '</ul>'
        '<h3>Near Future (Futur Proche)</h3>'
        '<p><strong>aller (present) + infinitive</strong>: <em>Je vais dîner.</em> (I am going to have dinner.)</p>'
    )
    aller.content_html_fr = (
        '<h2>Le verbe ALLER et le futur proche</h2>'
        '<p><strong>Aller</strong> est un verbe irrégulier indispensable pour indiquer un déplacement, demander des nouvelles et former le futur proche.</p>'
        '<h3>Conjugaison au présent</h3>'
        '<ul>'
        '<li><strong>Je vais</strong> — <em>Je vais à la gare.</em></li>'
        '<li><strong>Tu vas</strong> — <em>Tu vas où ?</em></li>'
        '<li><strong>Il / Elle / On va</strong> — <em>Il va au travail.</em></li>'
        '<li><strong>Nous allons</strong> — <em>Nous allons à Gand samedi.</em></li>'
        '<li><strong>Vous allez</strong> — <em>Vous allez bien ?</em></li>'
        '<li><strong>Ils / Elles vont</strong> — <em>Ils vont au cinéma ce soir.</em></li>'
        '</ul>'
        '<h3>Le futur proche</h3>'
        '<p><strong>aller (au présent) + infinitif</strong> : <em>Je vais dîner.</em></p>'
    )
    aller.save(update_fields=['content_html_en', 'content_html_fr'])
    print('Expanded EN/FR for lesson-aller')
