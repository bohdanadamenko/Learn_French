"""
Script to add the final 5-lesson CEFR A1-A2 Polish Pack (100% coverage: 90 lessons total)
with full multilingual content (UK, RU, EN, FR), interactive flip-cards, and quizzes:
  1. lesson-body-health            (Topic 4: Vocab)   - Body parts & feeling unwell (avoir mal à...)
  2. lesson-professions-studies    (Topic 4: Vocab)   - Professions (masc./fem.) & studies
  3. lesson-indefinites-tout-chaque (Topic 2: Grammar) - Tout/toute/tous/toutes, chaque, quelqu'un, plusieurs
  4. lesson-tech-internet          (Topic 4: Vocab)   - Technology, internet & social media
  5. lesson-reported-speech-a2     (Topic 3: Verbs)   - Basic reported speech (Il dit que / Elle demande si)
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "learn_french.settings")
django.setup()

from apps.lessons.models import Topic, Lesson
from apps.quizzes.models import Question, Choice


def make_flip_cards(cards, heading, subtitle, hint):
    items = []
    for front, back_fr, back_note in cards:
        items.append(
            f"""
        <div class="flip-card">
            <div class="flip-card-inner">
                <div class="flip-card-front">
                    <strong style="font-size:1.15rem; color:var(--accent-blue);">{front}</strong>
                    <span class="flip-hint">{hint}</span>
                </div>
                <div class="flip-card-back">
                    <strong style="font-size:1.05rem;">{back_fr}</strong>
                    <span style="font-size:0.82rem; margin-top:4px;">{back_note}</span>
                </div>
            </div>
        </div>"""
        )
    return f"""
    <h3>🃏 {heading}</h3>
    <p>{subtitle}</p>
    <div class="flip-grid">
        {"".join(items)}
    </div>
    """


def seed_polish_pack():
    t_grammar = Topic.objects.filter(id=2).first() or Topic.objects.filter(order=2).first()
    t_verbs = Topic.objects.filter(id=3).first() or Topic.objects.filter(order=3).first()
    t_vocab = Topic.objects.filter(id=4).first() or Topic.objects.filter(order=4).first()

    if not t_grammar or not t_verbs or not t_vocab:
        raise RuntimeError("Required topics (2, 3, 4) not found in DB.")

    # =========================================================================
    # 1. BODY PARTS & HEALTH (AVOIR MAL À)
    # =========================================================================
    l1_cards_ru = make_flip_cards(
        [
            ("У меня болит голова", "J'ai mal à la tête", "à la + жен. род (la tête)"),
            ("У меня болит спина / живот", "J'ai mal au dos / au ventre", "au + муж. род (le dos, le ventre)"),
            ("У меня болят зубы / глаза", "J'ai mal aux dents / aux yeux", "aux + мн. число"),
            ("У меня болит горло", "J'ai mal à la gorge", "Частый симптом простуды"),
            ("У меня температура / кашель", "J'ai de la fièvre / Je tousse", "de la fièvre [фьевр]"),
            ("Я простужен(а)", "Je suis enrhumé(e)", "[анрюмэ] — простуда = un rhume"),
        ],
        "Карточки для запоминания: Тело и самочувствие",
        "Нажмите на карточку, чтобы проверить выражение:",
        "Нажмите для перевода",
    )
    l1_cards_uk = make_flip_cards(
        [
            ("У мене болить голова", "J'ai mal à la tête", "à la + жін. рід (la tête)"),
            ("У мене болить спина / живіт", "J'ai mal au dos / au ventre", "au + чол. рід (le dos, le ventre)"),
            ("У мене болять зуби / очі", "J'ai mal aux dents / aux yeux", "aux + множина"),
            ("У мене болить горло", "J'ai mal à la gorge", "Частий симптом застуди"),
            ("У мене температура / кашель", "J'ai de la fièvre / Je tousse", "de la fièvre [ф'євр]"),
            ("Я застуджений(а)", "Je suis enrhumé(e)", "застуда = un rhume"),
        ],
        "Картки для запам'ятовування: Тіло та самопочуття",
        "Натисніть на картку, щоб перевірити вираз:",
        "Натисніть для перекладу",
    )
    l1_cards_en = make_flip_cards(
        [
            ("I have a headache", "J'ai mal à la tête", "à la + feminine"),
            ("I have a backache / stomachache", "J'ai mal au dos / au ventre", "au + masculine"),
            ("My teeth / eyes hurt", "J'ai mal aux dents / aux yeux", "aux + plural"),
            ("I have a sore throat", "J'ai mal à la gorge", "Common cold symptom"),
            ("I have a fever / I am coughing", "J'ai de la fièvre / Je tousse", "de la fièvre"),
            ("I have a cold", "Je suis enrhumé(e)", "un rhume = a cold"),
        ],
        "Flashcards: Body & Health",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l1_cards_fr = make_flip_cards(
        [
            ("🤕 Douleur + nom féminin", "J'ai mal à la tête / à la gorge", "Avoir mal à la..."),
            ("🦴 Douleur + nom masculin", "J'ai mal au dos / au ventre", "Avoir mal au..."),
            ("🦷👀 Douleur + pluriel", "J'ai mal aux dents / aux yeux", "Avoir mal aux..."),
            ("👂 Douleur + voyelle", "J'ai mal à l'oreille / à l'estomac", "Avoir mal à l'..."),
            ("🌡️ Symptômes courants", "J'ai de la fièvre / Je tousse", "Et : je suis fatigué(e)"),
            ("🤧 Petit rhume", "Je suis enrhumé(e)", "J'ai un rhume"),
        ],
        "Cartes mémoire : Le corps et la santé",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 2. PROFESSIONS & STUDIES
    # =========================================================================
    l2_cards_ru = make_flip_cards(
        [
            ("Пекарь (м / ж)", "Un boulanger / Une boulangère", "-er ➔ -ère"),
            ("Медбрат / Медсестра", "Un infirmier / Une infirmière", "-ier ➔ -ière"),
            ("Актёр / Актриса", "Un acteur / Une actrice", "-teur ➔ -trice"),
            ("Певец / Певица", "Un chanteur / Une chanteuse", "-eur ➔ -euse"),
            ("Врач / Архитектор / Журналист", "Médecin / Architecte / Journaliste", "Не меняются по роду!"),
            ("Сдавать экзамен / Получить диплом", "Passer un examen / Obtenir un diplôme", "⚠️ passer = сдавать (не «сдать успешно» = réussir!)"),
        ],
        "Карточки для запоминания: Профессии и учёба",
        "Нажмите на карточку, чтобы проверить форму:",
        "Нажмите для перевода",
    )
    l2_cards_uk = make_flip_cards(
        [
            ("Пекар (ч / ж)", "Un boulanger / Une boulangère", "-er ➔ -ère"),
            ("Медбрат / Медсестра", "Un infirmier / Une infirmière", "-ier ➔ -ière"),
            ("Актор / Акторка", "Un acteur / Une actrice", "-teur ➔ -trice"),
            ("Співак / Співачка", "Un chanteur / Une chanteuse", "-eur ➔ -euse"),
            ("Лікар / Архітектор / Журналіст", "Médecin / Architecte / Journaliste", "Не змінюються за родом!"),
            ("Складати іспит / Успішно скласти", "Passer un examen / Réussir un examen", "⚠️ passer ≠ réussir!"),
        ],
        "Картки для запам'ятовування: Професії та навчання",
        "Натисніть на картку, щоб перевірити форму:",
        "Натисніть для перекладу",
    )
    l2_cards_en = make_flip_cards(
        [
            ("Baker (m / f)", "Un boulanger / Une boulangère", "-er ➔ -ère"),
            ("Nurse (m / f)", "Un infirmier / Une infirmière", "-ier ➔ -ière"),
            ("Actor / Actress", "Un acteur / Une actrice", "-teur ➔ -trice"),
            ("Singer (m / f)", "Un chanteur / Une chanteuse", "-eur ➔ -euse"),
            ("Doctor / Architect / Journalist", "Médecin / Architecte / Journaliste", "Same form for m & f"),
            ("To take / To pass an exam", "Passer un examen / Réussir un examen", "False friend alert!"),
        ],
        "Flashcards: Professions & Studies",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l2_cards_fr = make_flip_cards(
        [
            ("🥖 Terminaison -er ➔ -ère", "Boulanger / Boulangère", "Infirmier / Infirmière"),
            ("🎬 Terminaison -teur ➔ -trice", "Acteur / Actrice", "Directeur / Directrice"),
            ("🎤 Terminaison -eur ➔ -euse", "Chanteur / Chanteuse", "Vendeur / Vendeuse"),
            ("💼 Sans changement de forme", "Journaliste, architecte, médecin", "Un / Une journaliste"),
            ("🎓 À l'université", "Suivre un cours / Étudier", "Un étudiant / Une étudiante"),
            ("📝 Attention au faux ami !", "Passer un examen ≠ Réussir un examen", "Passer = faire l'épreuve ; Réussir = avoir la moyenne"),
        ],
        "Cartes mémoire : Métiers et études",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 3. INDEFINITES (TOUT, CHAQUE, QUELQU'UN, QUELQUE CHOSE, PLUSIEURS)
    # =========================================================================
    l3_cards_ru = make_flip_cards(
        [
            ("Весь день / Вся неделя", "Toute la journée / Toute la semaine", "tout (м) / toute (ж)"),
            ("Каждый день (все дни)", "Tous les jours", "tous (м. мн.) / toutes (ж. мн.)"),
            ("Все (люди) + глагол в ед. ч.!", "Tout le monde est prêt", "⚠️ Глагол с tout le monde ВСЕГДА в 3-м лице ед. ч.!"),
            ("Каждый человек / Каждое утро", "Chaque personne / Chaque matin", "CHAQUE + единственное число!"),
            ("Кто-то / Что-то", "Quelqu'un / Quelque chose", "Отрицания: personne / rien"),
            ("Несколько друзей", "Plusieurs amis", "PLUSIEURS + мн. ч. (не меняется по роду!)"),
        ],
        "Карточки для запоминания: Tout, Chaque, Plusieurs",
        "Нажмите на карточку, чтобы проверить правило:",
        "Нажмите для перевода",
    )
    l3_cards_uk = make_flip_cards(
        [
            ("Весь день / Весь тиждень", "Toute la journée / Toute la semaine", "tout (ч) / toute (ж)"),
            ("Щодня (усі дні)", "Tous les jours", "tous (ч. мн.) / toutes (ж. мн.)"),
            ("Усі (люди) + дієслово в одн.!", "Tout le monde est prêt", "⚠️ Дієслово з tout le monde ЗАВЖДИ в однині!"),
            ("Кожна людина / Щоранку", "Chaque personne / Chaque matin", "CHAQUE + однина!"),
            ("Хтось / Щось", "Quelqu'un / Quelque chose", "Заперечення: personne / rien"),
            ("Кілька друзів", "Plusieurs amis", "PLUSIEURS + множина"),
        ],
        "Картки для запам'ятовування: Tout, Chaque, Plusieurs",
        "Натисніть на картку, щоб перевірити правило:",
        "Натисніть для перекладу",
    )
    l3_cards_en = make_flip_cards(
        [
            ("All day / All week", "Toute la journée / Toute la semaine", "tout (m) / toute (f)"),
            ("Every day", "Tous les jours", "tous (m.pl.) / toutes (f.pl.)"),
            ("Everyone (+ singular verb!)", "Tout le monde est prêt", "Always 3rd person singular!"),
            ("Each person / Every morning", "Chaque personne / Chaque matin", "CHAQUE + singular noun"),
            ("Someone / Something", "Quelqu'un / Quelque chose", "Negatives: personne / rien"),
            ("Several friends", "Plusieurs amis", "Always plural, invariable"),
        ],
        "Flashcards: Indefinites (Tout, Chaque, Plusieurs)",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l3_cards_fr = make_flip_cards(
        [
            ("📐 Accord de TOUT", "Tout / Toute / Tous / Toutes", "Tout le temps, toute la nuit, tous les jours, toutes les semaines"),
            ("👥 Tout le monde (+ singulier !)", "Tout le monde est là", "Verbe toujours au singulier"),
            ("1️⃣ Chaque (+ singulier !)", "Chaque matin / Chaque étudiant", "Jamais de pluriel après « chaque »"),
            ("👤 Une personne inconnue", "Quelqu'un", "Quelqu'un a appelé"),
            ("📦 Un objet inconnu", "Quelque chose", "Je veux boire quelque chose de frais"),
            ("🔢 Plus de deux (invariable)", "Plusieurs amis / Plusieurs fois", "Toujours suivi du pluriel"),
        ],
        "Cartes mémoire : Les indéfinis",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 4. TECHNOLOGY, INTERNET & SOCIAL MEDIA
    # =========================================================================
    l4_cards_ru = make_flip_cards(
        [
            ("Компьютер / Экран / Клавиатура", "Un ordinateur / Un écran / Un clavier", "Разг.: un ordi"),
            ("Пароль / Войти в аккаунт", "Un mot de passe / Se connecter", "Подключиться к Wi-Fi: se connecter au wifi"),
            ("Скачать файл / Приложение", "Télécharger un fichier / une application", "télécharger [тэлэшаржэ]"),
            ("Вложение (в письме)", "Une pièce jointe", "Je vous envoie le CV en pièce jointe"),
            ("Искать в интернете / Кликнуть", "Faire une recherche / Cliquer sur le lien", "un lien = ссылка"),
            ("Социальные сети / Сообщение", "Les réseaux sociaux / Un message", "partager = поделиться"),
        ],
        "Карточки для запоминания: Технологии и интернет",
        "Нажмите на карточку, чтобы проверить слово:",
        "Нажмите для перевода",
    )
    l4_cards_uk = make_flip_cards(
        [
            ("Комп'ютер / Екран / Клавіатура", "Un ordinateur / Un écran / Un clavier", "Розм.: un ordi"),
            ("Пароль / Увійти в акаунт", "Un mot de passe / Se connecter", "se connecter au wifi"),
            ("Завантажити файл / Додаток", "Télécharger un fichier / une application", "télécharger"),
            ("Вкладення (у листі)", "Une pièce jointe", "en pièce jointe"),
            ("Шукати в мережі / Натиснути на посилання", "Faire une recherche / Cliquer sur le lien", "un lien = посилання"),
            ("Соціальні мережі / Поділитися", "Les réseaux sociaux / Partager", "envoyer un message"),
        ],
        "Картки для запам'ятовування: Технології та інтернет",
        "Натисніть на картку, щоб перевірити слово:",
        "Натисніть для перекладу",
    )
    l4_cards_en = make_flip_cards(
        [
            ("Computer / Screen / Keyboard", "Un ordinateur / Un écran / Un clavier", "Casual: un ordi"),
            ("Password / To log in", "Un mot de passe / Se connecter", "se connecter au wifi"),
            ("To download a file / app", "Télécharger un fichier / une application", "télécharger"),
            ("Email attachment", "Une pièce jointe", "Veuillez trouver ci-joint / en pièce jointe"),
            ("To click on the link", "Cliquer sur le lien", "un lien = a link"),
            ("Social media / To share", "Les réseaux sociaux / Partager", "un réseau social"),
        ],
        "Flashcards: Tech & Internet",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l4_cards_fr = make_flip_cards(
        [
            ("💻 Matériel", "Un ordinateur, un écran, un clavier", "Un smartphone / un GSM 🇧🇪"),
            ("🔑 Sécurité", "Un mot de passe / Se connecter", "Ne jamais partager son mot de passe !"),
            ("⬇️ Obtenir un document en ligne", "Télécharger un fichier", "Ou une application"),
            ("📎 Fichier dans un e-mail", "Une pièce jointe", "En pièce jointe"),
            ("🔗 Naviguer sur le web", "Cliquer sur un lien", "Faire une recherche en ligne"),
            ("📱 Communiquer en ligne", "Les réseaux sociaux / Partager", "Envoyer un message"),
        ],
        "Cartes mémoire : Technologie et Internet",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 5. BASIC REPORTED SPEECH (A2 -> B1 BRIDGE)
    # =========================================================================
    l5_cards_ru = make_flip_cards(
        [
            ("Он говорит, что устал", "Il dit qu'il est fatigué", "Утверждение ➔ dire QUE"),
            ("Она спрашивает, свободен ли ты", "Elle demande si tu es libre", "Вопрос «да/нет» ➔ demander SI"),
            ("Он спрашивает, что я делаю", "Il demande ce que je fais", "Qu'est-ce que ➔ CE QUE!"),
            ("Он спрашивает, где я живу", "Il demande où j'habite", "Où / Quand / Comment сохраняются!"),
            ("Он говорит мне прийти (просьба)", "Il me dit de venir", "Impératif ➔ dire DE + инфинитив!"),
            ("Она объясняет, что опоздает", "Elle explique qu'elle sera en retard", "expliquer / répondre / penser QUE"),
        ],
        "Карточки для запоминания: Косвенная речь",
        "Нажмите на карточку, чтобы проверить переход:",
        "Нажмите для перевода",
    )
    l5_cards_uk = make_flip_cards(
        [
            ("Він каже, що втомився", "Il dit qu'il est fatigué", "Ствердження ➔ dire QUE"),
            ("Вона питає, чи ти вільний", "Elle demande si tu es libre", "Питання «так/ні» ➔ demander SI"),
            ("Він питає, що я роблю", "Il demande ce que je fais", "Qu'est-ce que ➔ CE QUE!"),
            ("Він питає, де я живу", "Il demande où j'habite", "Où / Quand / Comment зберігаються!"),
            ("Він каже мені прийти (прохання)", "Il me dit de venir", "Impératif ➔ dire DE + інфінітив!"),
            ("Вона пояснює, що запізниться", "Elle explique qu'elle sera en retard", "expliquer / répondre QUE"),
        ],
        "Картки для запам'ятовування: Непряма мова",
        "Натисніть на картку, щоб перевірити перехід:",
        "Натисніть для перекладу",
    )
    l5_cards_en = make_flip_cards(
        [
            ("He says that he is tired", "Il dit qu'il est fatigué", "Statement ➔ dire QUE"),
            ("She asks if you are free", "Elle demande si tu es libre", "Yes/no question ➔ demander SI"),
            ("He asks what I am doing", "Il demande ce que je fais", "Qu'est-ce que ➔ CE QUE!"),
            ("He asks where I live", "Il demande où j'habite", "Où / Quand / Comment stay the same"),
            ("He tells me to come (order)", "Il me dit de venir", "Imperative ➔ dire DE + infinitive!"),
            ("She explains that she'll be late", "Elle explique qu'elle sera en retard", "expliquer / répondre QUE"),
        ],
        "Flashcards: Basic Reported Speech",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l5_cards_fr = make_flip_cards(
        [
            ("💬 Phrase affirmative", "Il dit qu'il est fatigué", "Dire / expliquer / répondre + QUE"),
            ("❓ Question fermée (oui/non)", "Elle demande si tu es libre", "Est-ce que ➔ SI"),
            ("🔎 Question avec « Qu'est-ce que »", "Il demande ce que je fais", "Qu'est-ce que ➔ CE QUE"),
            ("📍 Question avec où / quand / pourquoi", "Il demande où j'habite", "Le mot interrogatif reste identique"),
            ("👉 Ordre / conseil (Impératif)", "« Viens ! » ➔ Il me dit de venir", "Dire / demander + DE + infinitif"),
            ("🔄 Changement de pronom", "« Je viens » ➔ Il dit qu'il vient", "Je → il/elle, mon → son..."),
        ],
        "Cartes mémoire : Le discours rapporté (A2)",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    lessons_data = [
        # =====================================================================
        # 1. BODY PARTS & HEALTH
        # =====================================================================
        {
            "topic": t_vocab,
            "order": 91,
            "data_lesson_id": "lesson-body-health",
            "title_uk": "🩺 Частини тіла та самопочуття (Avoir mal à...)",
            "title_ru": "🩺 Части тела и самочувствие (Avoir mal à...)",
            "title_en": "🩺 Body Parts & Feeling Unwell (Avoir mal à...)",
            "title_fr": "🩺 Le corps humain et exprimer la douleur (Avoir mal à...)",
            "content_html_ru": f"""
            <h2>Части тела и как сказать, что у вас болит</h2>
            <p>Чтобы объяснить врачу или в аптеке, где болит, во французском используется одна универсальная формула: <strong>AVOIR MAL À + часть тела</strong>.</p>

            <h3>1. 🧍 Основные части тела</h3>
            <div class="conjugation-grid">
                <div><strong>la tête</strong> — голова<br><strong>le visage</strong> — лицо</div>
                <div><strong>les yeux</strong> (un œil) — глаза<br><strong>le nez / la bouche / les oreilles</strong></div>
                <div><strong>la gorge</strong> — горло<br><strong>les dents (f.)</strong> — зубы</div>
                <div><strong>le dos / le ventre</strong> — спина / живот</div>
                <div><strong>le bras / la main</strong> — рука / кисть</div>
                <div><strong>la jambe / le pied / le genou</strong> — нога / стопа / колено</div>
            </div>

            <h3>2. 🩺 Формула боли: AVOIR MAL À...</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Слияние предлога À с артиклем</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Мужской род (le → au):</strong> <em>J'ai mal <strong>au</strong> dos / <strong>au</strong> ventre / <strong>au</strong> genou.</em></li>
                        <li><strong>Женский род (la → à la):</strong> <em>J'ai mal <strong>à la</strong> tête / <strong>à la</strong> gorge / <strong>à la</strong> jambe.</em></li>
                        <li><strong>Гласная (l' → à l'):</strong> <em>J'ai mal <strong>à l'</strong>oreille / <strong>à l'</strong>estomac.</em></li>
                        <li><strong>Множественное число (les → aux):</strong> <em>J'ai mal <strong>aux</strong> dents / <strong>aux</strong> yeux.</em></li>
                    </ul>
                </div>
            </div>
            {l1_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Частини тіла та як сказати, що у вас болить</h2>
            <div class="conjugation-grid">
                <div><strong>la tête</strong> — голова</div>
                <div><strong>les yeux / le nez / la bouche / les oreilles</strong></div>
                <div><strong>la gorge / les dents (f.)</strong> — горло / зуби</div>
                <div><strong>le dos / le ventre</strong> — спина / живіт</div>
                <div><strong>le bras / la main</strong> — рука / кисть</div>
                <div><strong>la jambe / le pied / le genou</strong> — нога / стопа / коліно</div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Формула: AVOIR MAL À + частина тіла</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>au</strong> (чол.): <em>J'ai mal <strong>au</strong> dos / <strong>au</strong> ventre.</em></li>
                        <li><strong>à la</strong> (жін.): <em>J'ai mal <strong>à la</strong> tête / <strong>à la</strong> gorge.</em></li>
                        <li><strong>à l'</strong> (голосна): <em>J'ai mal <strong>à l'</strong>oreille.</em></li>
                        <li><strong>aux</strong> (мн.): <em>J'ai mal <strong>aux</strong> dents / <strong>aux</strong> yeux.</em></li>
                    </ul>
                </div>
            </div>
            {l1_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Body Parts & Saying What Hurts (Avoir mal à...)</h2>
            <div class="conjugation-grid">
                <div><strong>la tête</strong> (head) / <strong>la gorge</strong> (throat)</div>
                <div><strong>les yeux</strong> (eyes) / <strong>les dents</strong> (teeth)</div>
                <div><strong>le dos</strong> (back) / <strong>le ventre</strong> (stomach)</div>
                <div><strong>le bras / la main</strong> (arm / hand)</div>
                <div><strong>la jambe / le pied</strong> (leg / foot)</div>
            </div>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Formula: AVOIR MAL + AU / À LA / À L' / AUX</div>
                <div class="callout-content">
                    <p><em>J'ai mal <strong>au</strong> dos, <strong>à la</strong> tête, <strong>à l'</strong>oreille, <strong>aux</strong> dents.</em></p>
                </div>
            </div>
            {l1_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Le corps humain et exprimer la douleur</h2>
            <p>Pour dire où l'on a mal, on utilise <strong>avoir mal + au / à la / à l' / aux</strong> :</p>
            <ul>
                <li><em>J'ai mal <strong>au</strong> dos / <strong>au</strong> ventre.</em></li>
                <li><em>J'ai mal <strong>à la</strong> tête / <strong>à la</strong> gorge.</em></li>
                <li><em>J'ai mal <strong>à l'</strong>oreille / <strong>aux</strong> dents.</em></li>
            </ul>
            {l1_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Заполните пропуск: « J'ai mal ___ dos. » (le dos — муж. род)",
                    "text_uk": "Заповніть пропуск: « J'ai mal ___ dos. » (le dos — чол. рід)",
                    "text_en": "Fill in the blank: 'J'ai mal ___ dos.' (le dos — masc.)",
                    "text_fr": "Complétez : « J'ai mal ___ dos. »",
                    "choices": [
                        ("au", "au", "au", "au", True),
                        ("à la", "à la", "à la", "à la", False),
                        ("aux", "aux", "aux", "aux", False),
                        ("du", "du", "du", "du", False),
                    ],
                },
                {
                    "text_ru": "Как сказать «У меня болят зубы» (les dents)?",
                    "text_uk": "Як сказати «У мене болять зуби» (les dents)?",
                    "text_en": "How do you say 'My teeth hurt'?",
                    "text_fr": "Complétez : « J'ai mal ___ dents. »",
                    "choices": [
                        ("J'ai mal aux dents.", "J'ai mal aux dents.", "J'ai mal aux dents.", "J'ai mal aux dents.", True),
                        ("J'ai mal à les dents.", "J'ai mal à les dents.", "J'ai mal à les dents.", "J'ai mal à les dents.", False),
                        ("Je suis mal aux dents.", "Je suis mal aux dents.", "Je suis mal aux dents.", "Je suis mal aux dents.", False),
                        ("J'ai mal au dents.", "J'ai mal au dents.", "J'ai mal au dents.", "J'ai mal au dents.", False),
                    ],
                },
                {
                    "text_ru": "Какой глагол используется в конструкции боли «У меня болит голова»?",
                    "text_uk": "Яке дієслово вживається у конструкції «У мене болить голова»?",
                    "text_en": "Which verb is used for 'I have a headache'?",
                    "text_fr": "Quel verbe utilise-t-on pour exprimer une douleur physique ?",
                    "choices": [
                        ("Avoir (J'ai mal à la tête)", "Avoir (J'ai mal à la tête)", "Avoir (J'ai mal à la tête)", "Avoir (J'ai mal à la tête)", True),
                        ("Être (Je suis mal à la tête)", "Être (Je suis mal à la tête)", "Être (Je suis mal à la tête)", "Être (Je suis mal à la tête)", False),
                        ("Faire (Je fais mal à la tête)", "Faire (Je fais mal à la tête)", "Faire (Je fais mal à la tête)", "Faire (Je fais mal à la tête)", False),
                        ("Aller (Je vais mal à la tête)", "Aller (Je vais mal à la tête)", "Aller (Je vais mal à la tête)", "Aller (Je vais mal à la tête)", False),
                    ],
                },
                {
                    "text_ru": "Что означает « J'ai de la fièvre »?",
                    "text_uk": "Що означає « J'ai de la fièvre »?",
                    "text_en": "What does 'J'ai de la fièvre' mean?",
                    "text_fr": "Que signifie « avoir de la fièvre » ?",
                    "choices": [
                        ("У меня температура / жар", "У мене температура / гарячка", "I have a fever", "Avoir une température corporelle élevée", True),
                        ("У меня болит ухо", "У мене болить вухо", "I have an earache", "Avoir mal à l'oreille", False),
                        ("Я голоден", "Я голодний", "I am hungry", "Avoir faim", False),
                        ("Я полон сил", "Я сповнений сил", "I feel energetic", "Être en pleine forme", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # 2. PROFESSIONS & STUDIES
        # =====================================================================
        {
            "topic": t_vocab,
            "order": 92,
            "data_lesson_id": "lesson-professions-studies",
            "title_uk": "👩‍🏫 Професії (чол. та жін. рід) і навчання",
            "title_ru": "👩‍🏫 Профессии (муж. и жен. род) и учёба",
            "title_en": "👩‍🏫 Professions (Masc. & Fem.) & Studies",
            "title_fr": "👩‍🏫 Les métiers (masculin / féminin) et les études",
            "content_html_ru": f"""
            <h2>Профессии (образование женского рода) и учёба</h2>
            <p>Рассказывая о своей профессии, не забудьте правило из урока <em>C'est / Il est</em>: после <strong>être</strong> перед профессией <strong>артикль НЕ ставится</strong> (<em>Elle est ingénieure</em>).</p>

            <h3>1. 👔 Как образуется женский род профессий</h3>
            <div class="conjugation-grid">
                <div><strong>-er ➔ -ère</strong><br>boulanger / boulangère<br>infirmier / infirmière</div>
                <div><strong>-eur ➔ -euse</strong><br>chanteur / chanteuse<br>vendeur / vendeuse</div>
                <div><strong>-teur ➔ -trice</strong><br>acteur / actrice<br>directeur / directrice</div>
                <div><strong>-ien ➔ -ienne</strong><br>musicien / musicienne<br>pharmacien / pharmacienne</div>
                <div><strong>Не меняются (-e)</strong><br>journaliste, architecte, dentiste, comptable</div>
                <div><strong>Обычное +e</strong><br>étudiant / étudiante, avocat / avocate</div>
            </div>

            <h3>2. 🎓 Учёба и университет</h3>
            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Ложный друг переводчика: PASSER vs RÉUSSIR un examen!</div>
                <div class="callout-content">
                    <p><strong>Passer un examen</strong> = сдавать (приходить на) экзамен (результат ещё неизвестен!).<br>
                    <strong>Réussir un examen</strong> = успешно сдать экзамен! (Антоним: <em>rater / échouer</em>.)</p>
                </div>
            </div>
            {l2_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Професії (жіночий рід) та навчання</h2>
            <div class="conjugation-grid">
                <div><strong>-er ➔ -ère :</strong> boulanger / boulangère, infirmier / infirmière</div>
                <div><strong>-eur ➔ -euse :</strong> chanteur / chanteuse, vendeur / vendeuse</div>
                <div><strong>-teur ➔ -trice :</strong> acteur / actrice, directeur / directrice</div>
                <div><strong>-ien ➔ -ienne :</strong> pharmacien / pharmacienne</div>
                <div><strong>Незмінні :</strong> journaliste, architecte, dentiste, médecin</div>
            </div>
            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ PASSER vs RÉUSSIR un examen!</div>
                <div class="callout-content">
                    <p><strong>Passer un examen</strong> = складати іспит (процес); <strong>Réussir un examen</strong> = успішно скласти!</p>
                </div>
            </div>
            {l2_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Professions (Gender Patterns) & Studies</h2>
            <div class="conjugation-grid">
                <div><strong>-er ➔ -ère:</strong> boulanger/ère, infirmier/ère</div>
                <div><strong>-eur ➔ -euse:</strong> chanteur/euse, vendeur/euse</div>
                <div><strong>-teur ➔ -trice:</strong> acteur/trice, directeur/trice</div>
                <div><strong>-ien ➔ -ienne:</strong> pharmacien/ienne</div>
                <div><strong>Unchanged:</strong> journaliste, architecte, médecin</div>
            </div>
            <p><strong>Watch out:</strong> <em>passer un examen</em> = to take an exam; <em>réussir un examen</em> = to pass an exam!</p>
            {l2_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Les métiers et les études</h2>
            <p>Rappel : pas d'article après <em>être</em> (<em>Il est médecin, elle est infirmière</em>). Attention : <em>passer un examen</em> (faire l'épreuve) ≠ <em>réussir un examen</em> (avoir la moyenne).</p>
            {l2_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Какая форма женского рода у профессии « acteur »?",
                    "text_uk": "Яка форма жіночого роду у професії « acteur »?",
                    "text_en": "What is the feminine form of 'acteur'?",
                    "text_fr": "Quel est le féminin de « acteur » ?",
                    "choices": [
                        ("actrice", "actrice", "actrice", "actrice", True),
                        ("acteuse", "acteuse", "acteuse", "acteuse", False),
                        ("acteure", "acteure", "acteure", "acteure", False),
                        ("actère", "actère", "actère", "actère", False),
                    ],
                },
                {
                    "text_ru": "Какая форма женского рода у профессии « infirmier » (медбрат)?",
                    "text_uk": "Яка форма жіночого роду у професії « infirmier »?",
                    "text_en": "What is the feminine form of 'infirmier' (nurse)?",
                    "text_fr": "Quel est le féminin de « infirmier » ?",
                    "choices": [
                        ("infirmière", "infirmière", "infirmière", "infirmière", True),
                        ("infirmieuse", "infirmieuse", "infirmieuse", "infirmieuse", False),
                        ("infirmitrice", "infirmitrice", "infirmitrice", "infirmitrice", False),
                        ("infirmienne", "infirmienne", "infirmienne", "infirmienne", False),
                    ],
                },
                {
                    "text_ru": "Что означает фраза « Demain, je passe un examen »?",
                    "text_uk": "Що означає фраза « Demain, je passe un examen »?",
                    "text_en": "What does 'Demain, je passe un examen' mean?",
                    "text_fr": "Que signifie « passer un examen » ?",
                    "choices": [
                        ("Завтра я сдаю (иду на) экзамен", "Завтра я складаю іспит", "Tomorrow I am taking an exam", "Faire l'épreuve d'un examen", True),
                        ("Завтра я гарантированно сдам экзамен на отлично", "Завтра я гарантовано складу іспит", "Tomorrow I will definitely pass an exam", "Réussir obligatoirement l'examen", False),
                        ("Завтра я пропущу экзамен", "Завтра я пропущу іспит", "Tomorrow I will skip the exam", "Ne pas aller à l'examen", False),
                        ("Завтра я проверяю экзамены", "Завтра я перевіряю іспити", "Tomorrow I am grading exams", "Corriger les copies", False),
                    ],
                },
                {
                    "text_ru": "Выберите правильную фразу: «Моя сестра — журналистка»:",
                    "text_uk": "Оберіть правильне речення: «Моя сестра — журналістка»:",
                    "text_en": "Choose the correct sentence: 'My sister is a journalist':",
                    "text_fr": "Quelle phrase est correcte ?",
                    "choices": [
                        ("Ma sœur est journaliste.", "Ma sœur est journaliste.", "Ma sœur est journaliste.", "Ma sœur est journaliste.", True),
                        ("Ma sœur est une journaliste.", "Ma sœur est une journaliste.", "Ma sœur est une journaliste.", "Ma sœur est une journaliste.", False),
                        ("Ma sœur est journalistice.", "Ma sœur est journalistice.", "Ma sœur est journalistice.", "Ma sœur est journalistice.", False),
                        ("Ma sœur a journaliste.", "Ma sœur a journaliste.", "Ma sœur a journaliste.", "Ma sœur a journaliste.", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # 3. INDEFINITES (TOUT, CHAQUE, QUELQU'UN, QUELQUE CHOSE, PLUSIEURS)
        # =====================================================================
        {
            "topic": t_grammar,
            "order": 93,
            "data_lesson_id": "lesson-indefinites-tout-chaque",
            "title_uk": "🌐 Неозначені слова (Tout, Tous, Chaque, Quelqu'un, Plusieurs)",
            "title_ru": "🌐 Неопределённые слова (Tout, Tous, Chaque, Quelqu'un, Plusieurs)",
            "title_en": "🌐 Indefinites (Tout, Tous, Chaque, Quelqu'un, Plusieurs)",
            "title_fr": "🌐 Les indéfinis (Tout, Chaque, Quelqu'un, Quelque chose, Plusieurs)",
            "content_html_ru": f"""
            <h2>Слова «весь / все / каждый / кто-то / несколько» (уровень A2)</h2>
            <p>Эти слова встречаются в каждом втором диалоге и тексте на уровне A2. Запомните их простые правила согласования.</p>

            <h3>1. 📐 4 формы слова TOUT («весь / все»)</h3>
            <div class="conjugation-grid">
                <div><strong>tout</strong> (муж. ед.)<br><em>tout le temps, tout le monde</em></div>
                <div><strong>toute</strong> (жен. ед.)<br><em>toute la journée, toute la famille</em></div>
                <div><strong>tous</strong> (муж. мн.)<br><em>tous les jours, tous mes amis</em></div>
                <div><strong>toutes</strong> (жен. мн.)<br><em>toutes les semaines, toutes les filles</em></div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Две главные ловушки A2!</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Tout le monde</strong> (= «все люди») — всегда <strong>единственное число</strong>: <em>Tout le monde <strong>est</strong> content !</em> (НЕ *sont!)</li>
                        <li>После <strong>chaque</strong> («каждый») всегда <strong>единственное число БЕЗ артикля</strong>: <em>chaque jour, chaque personne</em> (= <em>tous les jours</em>).</li>
                        <li>После <strong>plusieurs</strong> («несколько») всегда <strong>множественное число БЕЗ артикля</strong>: <em>plusieurs amis, plusieurs fois</em>.</li>
                    </ul>
                </div>
            </div>
            {l3_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Слова «весь / усі / кожен / хтось / кілька» (рівень A2)</h2>
            <div class="conjugation-grid">
                <div><strong>tout</strong> (чол. одн.): <em>tout le monde</em></div>
                <div><strong>toute</strong> (жін. одн.): <em>toute la journée</em></div>
                <div><strong>tous</strong> (чол. мн.): <em>tous les jours</em></div>
                <div><strong>toutes</strong> (жін. мн.): <em>toutes les semaines</em></div>
            </div>
            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Запам'ятайте!</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Tout le monde</strong> + дієслово в <strong>однині</strong>: <em>Tout le monde <strong>est</strong> prêt.</em></li>
                        <li><strong>Chaque</strong> + <strong>однина</strong>: <em>chaque matin</em>.</li>
                        <li><strong>Plusieurs</strong> + <strong>множина</strong>: <em>plusieurs amis</em>.</li>
                    </ul>
                </div>
            </div>
            {l3_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Indefinites: Tout, Chaque, Quelqu'un, Quelque chose, Plusieurs</h2>
            <div class="conjugation-grid">
                <div><strong>tout</strong> (m.sg.): <em>tout le monde</em></div>
                <div><strong>toute</strong> (f.sg.): <em>toute la journée</em></div>
                <div><strong>tous</strong> (m.pl.): <em>tous les jours</em></div>
                <div><strong>toutes</strong> (f.pl.): <em>toutes les semaines</em></div>
            </div>
            <p><strong>Key rules:</strong> <em>Tout le monde</em> takes a <strong>singular</strong> verb (<em>est</em>); <em>chaque</em> + singular; <em>plusieurs</em> + plural.</p>
            {l3_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Les indéfinis : Tout, Chaque, Quelqu'un, Plusieurs</h2>
            <p><strong>Tout / Toute / Tous / Toutes</strong> s'accordent avec le nom. <strong>Tout le monde</strong> prend toujours un verbe au singulier. <strong>Chaque</strong> + singulier ; <strong>Plusieurs</strong> + pluriel.</p>
            {l3_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильный глагол: « Tout le monde ___ prêt pour partir ! »",
                    "text_uk": "Оберіть правильне дієслово: « Tout le monde ___ prêt pour partir ! »",
                    "text_en": "Choose the right verb: 'Tout le monde ___ prêt pour partir !'",
                    "text_fr": "Complétez : « Tout le monde ___ prêt pour partir ! »",
                    "choices": [
                        ("est", "est", "est", "est", True),
                        ("sont", "sont", "sont", "sont", False),
                        ("sommes", "sommes", "sommes", "sommes", False),
                        ("êtes", "êtes", "êtes", "êtes", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « Il travaille ___ la journée. » (la journée — жен. ед.)",
                    "text_uk": "Заповніть пропуск: « Il travaille ___ la journée. » (la journée — жін. одн.)",
                    "text_en": "Fill in the blank: 'Il travaille ___ la journée.' (la journée — fem. sg.)",
                    "text_fr": "Complétez : « Il travaille ___ la journée. »",
                    "choices": [
                        ("toute", "toute", "toute", "toute", True),
                        ("tout", "tout", "tout", "tout", False),
                        ("tous", "tous", "tous", "tous", False),
                        ("toutes", "toutes", "toutes", "toutes", False),
                    ],
                },
                {
                    "text_ru": "Какая фраза грамматически правильна?",
                    "text_uk": "Яке речення є граматично правильним?",
                    "text_en": "Which sentence is grammatically correct?",
                    "text_fr": "Quelle phrase est correcte ?",
                    "choices": [
                        ("Chaque matin, je bois un café.", "Chaque matin, je bois un café.", "Chaque matin, je bois un café.", "Chaque matin, je bois un café.", True),
                        ("Chaque matins, je bois un café.", "Chaque matins, je bois un café.", "Chaque matins, je bois un café.", "Chaque matins, je bois un café.", False),
                        ("Chaque le matin, je bois un café.", "Chaque le matin, je bois un café.", "Chaque le matin, je bois un café.", "Chaque le matin, je bois un café.", False),
                        ("Plusieurs matin, je bois un café.", "Plusieurs matin, je bois un café.", "Plusieurs matin, je bois un café.", "Plusieurs matin, je bois un café.", False),
                    ],
                },
                {
                    "text_ru": "Как сказать «Я купил несколько книг»?",
                    "text_uk": "Як сказати «Я купив кілька книг»?",
                    "text_en": "How do you say 'I bought several books'?",
                    "text_fr": "Complétez : « J'ai acheté ___ livres. »",
                    "choices": [
                        ("plusieurs", "plusieurs", "plusieurs", "plusieurs", True),
                        ("chaque", "chaque", "chaque", "chaque", False),
                        ("tout", "tout", "tout", "tout", False),
                        ("quelqu'un", "quelqu'un", "quelqu'un", "quelqu'un", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # 4. TECHNOLOGY, INTERNET & SOCIAL MEDIA
        # =====================================================================
        {
            "topic": t_vocab,
            "order": 94,
            "data_lesson_id": "lesson-tech-internet",
            "title_uk": "💻 Інтернет, технології та соцмережі",
            "title_ru": "💻 Интернет, технологии и соцсети",
            "title_en": "💻 Technology, Internet & Social Media",
            "title_fr": "💻 Internet, technologie et réseaux sociaux",
            "content_html_ru": f"""
            <h2>Повседневная цифровая лексика на французском</h2>
            <p>Эти слова пригодятся на работе, при заполнении онлайн-форм в Бельгии (itsme, e-mail) и на экзамене DELF A2.</p>

            <div class="conjugation-grid">
                <div><strong>l'ordinateur (l'ordi)</strong> — компьютер<br><strong>l'écran / le clavier / la souris</strong></div>
                <div><strong>le mot de passe</strong> — пароль<br><strong>se connecter / se déconnecter</strong></div>
                <div><strong>télécharger</strong> — скачивать<br><strong>enregistrer / supprimer</strong> — сохранить / удалить</div>
                <div><strong>envoyer un mail / une pièce jointe</strong> — отправить письмо / вложение</div>
                <div><strong>un site web / un lien / cliquer</strong> — сайт / ссылка / кликнуть</div>
                <div><strong>les réseaux sociaux / partager</strong> — соцсети / поделиться</div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Бельгийское слово дня: un GSM !</div>
                <div class="callout-content">
                    <p>Во Франции мобильный телефон называют <em>un portable</em>, а в Бельгии 🇧🇪 почти всегда говорят <strong>un GSM</strong> [жэ-эс-эм] (<em>Quel est ton numéro de GSM ?</em>)!</p>
                </div>
            </div>
            {l4_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Повсякденна цифрова лексика французькою</h2>
            <div class="conjugation-grid">
                <div><strong>l'ordinateur / l'écran / le clavier</strong></div>
                <div><strong>le mot de passe / se connecter</strong></div>
                <div><strong>télécharger / enregistrer / supprimer</strong></div>
                <div><strong>une pièce jointe / un lien / cliquer</strong></div>
                <div><strong>les réseaux sociaux / partager</strong></div>
            </div>
            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Бельгійське слово: un GSM !</div>
                <div class="callout-content">
                    <p>У Бельгії мобільний телефон називають <strong>un GSM</strong> [же-ес-ем] (у Франції — <em>un portable</em>).</p>
                </div>
            </div>
            {l4_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Everyday Digital & Internet Vocabulary</h2>
            <div class="conjugation-grid">
                <div><strong>l'ordinateur / l'écran / le clavier</strong></div>
                <div><strong>le mot de passe / se connecter</strong></div>
                <div><strong>télécharger / enregistrer / supprimer</strong></div>
                <div><strong>une pièce jointe / un lien / cliquer</strong></div>
                <div><strong>les réseaux sociaux / partager</strong></div>
            </div>
            <p><strong>🇧🇪 Belgian tip:</strong> In Belgium, a mobile phone is called <strong>un GSM</strong> (in France: <em>un portable</em>).</p>
            {l4_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Internet, technologie et réseaux sociaux</h2>
            <p>Vocabulaire clé : <em>ordinateur, écran, clavier, mot de passe, se connecter, télécharger, pièce jointe, lien, cliquer, réseaux sociaux</em>. En Belgique 🇧🇪 : <strong>un GSM</strong> = un téléphone portable.</p>
            {l4_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Как сказать по-французски «вложение» (прикреплённый файл в email)?",
                    "text_uk": "Як сказати французькою «вкладення» (прикріплений файл в email)?",
                    "text_en": "How do you say 'email attachment' in French?",
                    "text_fr": "Comment appelle-t-on un fichier attaché à un e-mail ?",
                    "choices": [
                        ("Une pièce jointe", "Une pièce jointe", "Une pièce jointe", "Une pièce jointe", True),
                        ("Un mot de passe", "Un mot de passe", "Un mot de passe", "Un mot de passe", False),
                        ("Un écran", "Un écran", "Un écran", "Un écran", False),
                        ("Un clavier", "Un clavier", "Un clavier", "Un clavier", False),
                    ],
                },
                {
                    "text_ru": "Что означает глагол « télécharger »?",
                    "text_uk": "Що означає дієслово « télécharger »?",
                    "text_en": "What does the verb 'télécharger' mean?",
                    "text_fr": "Que signifie le verbe « télécharger » ?",
                    "choices": [
                        ("Скачивать (файл / приложение)", "Завантажувати (файл / додаток)", "To download", "Récupérer un fichier ou une application depuis Internet", True),
                        ("Удалять", "Видаляти", "To delete", "Effacer un document", False),
                        ("Звонить по телефону", "Телефонувати", "To call on the phone", "Téléphoner à quelqu'un", False),
                        ("Выключать компьютер", "Вимикати комп'ютер", "To turn off the computer", "Éteindre l'ordinateur", False),
                    ],
                },
                {
                    "text_ru": "Как в Бельгии 🇧🇪 обычно называют мобильный телефон?",
                    "text_uk": "Як у Бельгії 🇧🇪 зазвичай називають мобільний телефон?",
                    "text_en": "What is a mobile phone commonly called in Belgium 🇧🇪?",
                    "text_fr": "Comment appelle-t-on un téléphone portable en Belgique 🇧🇪 ?",
                    "choices": [
                        ("Un GSM", "Un GSM", "Un GSM", "Un GSM", True),
                        ("Un écran", "Un écran", "Un écran", "Un écran", False),
                        ("Un lien", "Un lien", "Un lien", "Un lien", False),
                        ("Un réseau", "Un réseau", "Un réseau", "Un réseau", False),
                    ],
                },
                {
                    "text_ru": "Как сказать «пароль» по-французски?",
                    "text_uk": "Як сказати «пароль» французькою?",
                    "text_en": "How do you say 'password' in French?",
                    "text_fr": "Quel mot signifie « password » en français ?",
                    "choices": [
                        ("Un mot de passe", "Un mot de passe", "Un mot de passe", "Un mot de passe", True),
                        ("Un mot de lien", "Un mot de lien", "Un mot de lien", "Un mot de lien", False),
                        ("Une pièce jointe", "Une pièce jointe", "Une pièce jointe", "Une pièce jointe", False),
                        ("Un clavier", "Un clavier", "Un clavier", "Un clavier", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # 5. BASIC REPORTED SPEECH (A2 -> B1 BRIDGE)
        # =====================================================================
        {
            "topic": t_verbs,
            "order": 95,
            "data_lesson_id": "lesson-reported-speech-a2",
            "title_uk": "💬 Базова непряма мова (Il dit que / Elle demande si)",
            "title_ru": "💬 Базовая косвенная речь (Il dit que / Elle demande si)",
            "title_en": "💬 Basic Reported Speech (Il dit que / Elle demande si)",
            "title_fr": "💬 Le discours rapporté au présent (Il dit que / Elle demande si)",
            "content_html_ru": f"""
            <h2>Как пересказать чужие слова (мостик A2 → B1)</h2>
            <p>Когда вводный глагол стоит в настоящем времени (<em>il dit, elle demande, ils expliquent</em>), время в придаточном предложении <strong>не меняется</strong> — меняются только местоимения и связка!</p>

            <h3>1. 🧭 4 простые формулы пересказа</h3>
            <div class="conjugation-grid">
                <div><strong>1. Утверждение ➔ QUE / QU'</strong><br><em>« Je suis prêt. »</em><br>➔ Il dit <strong>qu'</strong>il est prêt.</div>
                <div><strong>2. Вопрос «да/нет» ➔ SI</strong><br><em>« Est-ce que tu viens ? »</em><br>➔ Elle demande <strong>si</strong> je viens.</div>
                <div><strong>3. Вопрос «Что?» ➔ CE QUE</strong><br><em>« Qu'est-ce que tu fais ? »</em><br>➔ Il demande <strong>ce que</strong> je fais.</div>
                <div><strong>4. Просьба / Impératif ➔ DE + инф.</strong><br><em>« Attends-moi ! »</em><br>➔ Il me dit <strong>de</strong> l'attendre.</div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Вопросительные слова Où, Quand, Comment, Pourquoi сохраняются!</div>
                <div class="callout-content">
                    <p><em>« Où habites-tu ? »</em> ➔ <em>Il demande <strong>où</strong> j'habite.</em> (Только прямой порядок слов — без инверсии и без <em>est-ce que</em>!)</p>
                </div>
            </div>
            {l5_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Як переказати чужі слова (місток A2 → B1)</h2>
            <div class="conjugation-grid">
                <div><strong>1. Ствердження ➔ QUE / QU'</strong><br><em>Il dit <strong>qu'</strong>il est prêt.</em></div>
                <div><strong>2. Питання «так/ні» ➔ SI</strong><br><em>Elle demande <strong>si</strong> je viens.</em></div>
                <div><strong>3. «Qu'est-ce que» ➔ CE QUE</strong><br><em>Il demande <strong>ce que</strong> je fais.</em></div>
                <div><strong>4. Impératif ➔ DE + інф.</strong><br><em>Il me dit <strong>de</strong> venir.</em></div>
            </div>
            <p>Слова <em>où, quand, comment, pourquoi</em> зберігаються з прямим порядком слів: <em>Il demande <strong>où</strong> j'habite.</em></p>
            {l5_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Reporting What Someone Said (A2 → B1 Bridge)</h2>
            <div class="conjugation-grid">
                <div><strong>Statement ➔ QUE / QU'</strong><br><em>Il dit <strong>qu'</strong>il est prêt.</em></div>
                <div><strong>Yes/No Question ➔ SI</strong><br><em>Elle demande <strong>si</strong> je viens.</em></div>
                <div><strong>"Qu'est-ce que" ➔ CE QUE</strong><br><em>Il demande <strong>ce que</strong> je fais.</em></div>
                <div><strong>Imperative ➔ DE + infinitive</strong><br><em>Il me dit <strong>de</strong> venir.</em></div>
            </div>
            {l5_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Le discours rapporté au présent (A2)</h2>
            <div class="conjugation-grid">
                <div><strong>Affirmation :</strong> dire <strong>que / qu'</strong></div>
                <div><strong>Question oui/non :</strong> demander <strong>si</strong></div>
                <div><strong>Qu'est-ce que :</strong> demander <strong>ce que</strong></div>
                <div><strong>Impératif :</strong> dire / demander <strong>de</strong> + infinitif</div>
            </div>
            {l5_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Переведите в косвенную речь: « Est-ce que tu es libre ce soir ? » ➔ Elle demande ___",
                    "text_uk": "Переведіть у непряму мову: « Est-ce que tu es libre ce soir ? » ➔ Elle demande ___",
                    "text_en": "Report this yes/no question: 'Est-ce que tu es libre ?' ➔ Elle demande ___",
                    "text_fr": "Transformez au discours rapporté : « Est-ce que tu es libre ? » ➔ Elle demande ___",
                    "choices": [
                        ("si je suis libre ce soir.", "si je suis libre ce soir.", "si je suis libre ce soir.", "si je suis libre ce soir.", True),
                        ("que je suis libre ce soir.", "que je suis libre ce soir.", "que je suis libre ce soir.", "que je suis libre ce soir.", False),
                        ("est-ce que je suis libre ce soir.", "est-ce que je suis libre ce soir.", "est-ce que je suis libre ce soir.", "est-ce que je suis libre ce soir.", False),
                        ("ce que je suis libre ce soir.", "ce que je suis libre ce soir.", "ce que je suis libre ce soir.", "ce que je suis libre ce soir.", False),
                    ],
                },
                {
                    "text_ru": "Переведите просьбу: « Viens à 18h ! » ➔ Il me dit ___",
                    "text_uk": "Переведіть прохання: « Viens à 18h ! » ➔ Il me dit ___",
                    "text_en": "Report this request: 'Viens à 18h !' ➔ Il me dit ___",
                    "text_fr": "Transformez : « Viens à 18h ! » ➔ Il me dit ___",
                    "choices": [
                        ("de venir à 18h.", "de venir à 18h.", "de venir à 18h.", "de venir à 18h.", True),
                        ("que venir à 18h.", "que venir à 18h.", "que venir à 18h.", "que venir à 18h.", False),
                        ("si venir à 18h.", "si venir à 18h.", "si venir à 18h.", "si venir à 18h.", False),
                        ("à venir à 18h.", "à venir à 18h.", "à venir à 18h.", "à venir à 18h.", False),
                    ],
                },
                {
                    "text_ru": "Переведите вопрос: « Qu'est-ce que tu manges ? » ➔ Il demande ___",
                    "text_uk": "Переведіть питання: « Qu'est-ce que tu manges ? » ➔ Il demande ___",
                    "text_en": "Report this question: 'Qu'est-ce que tu manges ?' ➔ Il demande ___",
                    "text_fr": "Transformez : « Qu'est-ce que tu manges ? » ➔ Il demande ___",
                    "choices": [
                        ("ce que je mange.", "ce que je mange.", "ce que je mange.", "ce que je mange.", True),
                        ("que je mange.", "que je mange.", "que je mange.", "que je mange.", False),
                        ("si je mange.", "si je mange.", "si je mange.", "si je mange.", False),
                        ("qu'est-ce que je mange.", "qu'est-ce que je mange.", "qu'est-ce que je mange.", "qu'est-ce que je mange.", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « Paul dit ___ il habite à Gand. »",
                    "text_uk": "Заповніть пропуск: « Paul dit ___ il habite à Gand. »",
                    "text_en": "Fill in the blank: 'Paul dit ___ il habite à Gand.'",
                    "text_fr": "Complétez : « Paul dit ___ il habite à Gand. »",
                    "choices": [
                        ("qu' (qu'il habite)", "qu' (qu'il habite)", "qu' (qu'il habite)", "qu' (qu'il habite)", True),
                        ("si (s'il habite)", "si (s'il habite)", "si (s'il habite)", "si (s'il habite)", False),
                        ("de (d'il habite)", "de (d'il habite)", "de (d'il habite)", "de (d'il habite)", False),
                        ("ce qu' (ce qu'il habite)", "ce qu' (ce qu'il habite)", "ce qu' (ce qu'il habite)", "ce qu' (ce qu'il habite)", False),
                    ],
                },
            ],
        },
    ]

    for l_data in lessons_data:
        lesson, l_created = Lesson.objects.update_or_create(
            data_lesson_id=l_data["data_lesson_id"],
            defaults={
                "topic": l_data["topic"],
                "order": l_data["order"],
                "title": l_data["title_uk"],
                "title_uk": l_data["title_uk"],
                "title_ru": l_data["title_ru"],
                "title_en": l_data["title_en"],
                "title_fr": l_data["title_fr"],
                "content_html": l_data["content_html_uk"],
                "content_html_uk": l_data["content_html_uk"],
                "content_html_ru": l_data["content_html_ru"],
                "content_html_en": l_data["content_html_en"],
                "content_html_fr": l_data["content_html_fr"],
            },
        )
        print(f"  Lesson {'created' if l_created else 'updated'}: [{lesson.order}] {lesson.data_lesson_id} ({lesson.topic.title_ru})")

        lesson.questions.all().delete()
        for q_idx, q_data in enumerate(l_data["questions"], start=1):
            question = Question.objects.create(
                lesson=lesson,
                order=q_idx,
                text=q_data["text_uk"],
                text_uk=q_data["text_uk"],
                text_ru=q_data["text_ru"],
                text_en=q_data["text_en"],
                text_fr=q_data["text_fr"],
            )
            for c_ru, c_uk, c_en, c_fr, is_corr in q_data["choices"]:
                Choice.objects.create(
                    question=question,
                    text=c_uk,
                    text_uk=c_uk,
                    text_ru=c_ru,
                    text_en=c_en,
                    text_fr=c_fr,
                    is_correct=is_corr,
                )


if __name__ == "__main__":
    seed_polish_pack()
    print("A1-A2 Polish Pack (5 lessons) seeded successfully!")
