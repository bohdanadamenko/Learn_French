"""
Script to add Pack 3 of missing CEFR A2 core grammar lessons (6 lessons)
with full multilingual content (UK, RU, EN, FR), interactive flip-cards, and quizzes:
  1. lesson-comparatif-superlatif        (Topic 2: Grammar) - Comparatif & Superlatif
  2. lesson-passe-recent-present-continu (Topic 3: Verbs)   - Passé Récent & Présent Continu
  3. lesson-complex-negation             (Topic 2: Grammar) - Ne... jamais, plus, rien, personne, que
  4. lesson-relatifs-qui-que-ou          (Topic 2: Grammar) - Pronoms relatifs (qui, que, où)
  5. lesson-time-markers                 (Topic 2: Grammar) - Depuis, pendant, il y a, dans, pour
  6. lesson-savoir-connaitre-3rd-group   (Topic 3: Verbs)   - Savoir vs Connaître & key 3rd-group verbs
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


def seed_a2_grammar_pack():
    t_grammar = Topic.objects.filter(id=2).first() or Topic.objects.filter(order=2).first()
    t_verbs = Topic.objects.filter(id=3).first() or Topic.objects.filter(order=3).first()

    if not t_grammar or not t_verbs:
        raise RuntimeError("Required topics (Topic 2 Grammar / Topic 3 Verbs) not found in DB.")

    # =========================================================================
    # 1. COMPARATIF & SUPERLATIF
    # =========================================================================
    l1_cards_ru = make_flip_cards(
        [
            ("Быстрее, чем...", "Plus rapide que...", "[плю рапид кё] — сравнение (+)"),
            ("Менее дорогой, чем...", "Moins cher que...", "[муэн шэр кё] — сравнение (-)"),
            ("Такой же большой, как...", "Aussi grand que...", "[оси гран кё] — равенство (=)"),
            ("Лучше (прилагательное: bon)", "Meilleur(e) que...", "[мэйёр кё] — НЕ *plus bon!"),
            ("Лучше (наречие: bien)", "Mieux que...", "[мьё кё] — НЕ *plus bien!"),
            ("Самый красивый город", "La plus belle ville", "[ля плю бэль виль] — превосходная степень"),
        ],
        "Карточки для запоминания: Степени сравнения",
        "Нажмите на карточку, чтобы проверить форму:",
        "Нажмите для перевода",
    )
    l1_cards_uk = make_flip_cards(
        [
            ("Швидший, ніж...", "Plus rapide que...", "[плю рапід кьо] — порівняння (+)"),
            ("Менш дорогий, ніж...", "Moins cher que...", "[муен шер кьо] — порівняння (-)"),
            ("Такий самий великий, як...", "Aussi grand que...", "[осі гран кьо] — рівність (=)"),
            ("Кращий (прикметник: bon)", "Meilleur(e) que...", "[мейор кьо] — НЕ *plus bon!"),
            ("Краще (прислівник: bien)", "Mieux que...", "[мйо кьо] — НЕ *plus bien!"),
            ("Найкрасивіше місто", "La plus belle ville", "[ля плю бель віль] — найвищий ступінь"),
        ],
        "Картки для запам'ятовування: Ступені порівняння",
        "Натисніть на картку, щоб перевірити форму:",
        "Натисніть для перекладу",
    )
    l1_cards_en = make_flip_cards(
        [
            ("Faster than...", "Plus rapide que...", "Superiority (+)"),
            ("Less expensive than...", "Moins cher que...", "Inferiority (-)"),
            ("As tall as...", "Aussi grand que...", "Equality (=)"),
            ("Better (adjective: bon)", "Meilleur(e) que...", "NEVER *plus bon!"),
            ("Better (adverb: bien)", "Mieux que...", "NEVER *plus bien!"),
            ("The most beautiful city", "La plus belle ville", "Superlative"),
        ],
        "Flashcards: Comparatives & Superlatives",
        "Click a card to flip it and check the form:",
        "Click to flip",
    )
    l1_cards_fr = make_flip_cards(
        [
            ("➕ Supériorité (adjectif)", "Plus rapide que...", "Le train est plus rapide que le bus"),
            ("➖ Infériorité (adjectif)", "Moins cher que...", "Le vélo est moins cher que la voiture"),
            ("🟰 Égalité (adjectif)", "Aussi grand que...", "Paul est aussi grand que Marc"),
            ("⭐ Comparatif de « bon »", "Meilleur(e)", "Jamais « plus bon » !"),
            ("⭐ Comparatif de « bien »", "Mieux", "Il parle mieux français que moi"),
            ("🏆 Superlatif", "Le / La / Les plus (+ adj.)", "Bruges est l'une des plus belles villes"),
        ],
        "Cartes mémoire : Comparatif et superlatif",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 2. PASSÉ RÉCENT & PRÉSENT CONTINU
    # =========================================================================
    l2_cards_ru = make_flip_cards(
        [
            ("Я только что приехал", "Je viens d'arriver", "[жё вьен даривэ] — venir de + inf."),
            ("Он только что позвонил", "Il vient de téléphoner", "[иль вьен дё тэлэфонэ]"),
            ("Мы только что пообедали", "Nous venons de déjeuner / dîner", "[ну вёнон дё...]"),
            ("Я прямо сейчас работаю", "Je suis en train de travailler", "[жё сюи-з-ан трэн дё травайе]"),
            ("Она сейчас готовит", "Elle est en train de cuisiner", "[эль эт-ан трэн дё кюизинэ]"),
            ("Что ты сейчас делаешь?", "Qu'est-ce que tu es en train de faire ?", "Длительное действие в момент речи"),
        ],
        "Карточки для запоминания: Passé Récent & Présent Continu",
        "Нажмите на карточку, чтобы проверить конструкцию:",
        "Нажмите для перевода",
    )
    l2_cards_uk = make_flip_cards(
        [
            ("Я щойно приїхав", "Je viens d'arriver", "[жьо в'єн даріве] — venir de + inf."),
            ("Він щойно зателефонував", "Il vient de téléphoner", "[іль в'єн дьо телефоне]"),
            ("Ми щойно пообідали", "Nous venons de déjeuner / dîner", "[ну вьонон дьо...]"),
            ("Я прямо зараз працюю", "Je suis en train de travailler", "[жьо сюї-з-ан трен дьо травайє]"),
            ("Вона зараз готує", "Elle est en train de cuisiner", "[ель ет-ан трен дьо кюїзіне]"),
            ("Що ти зараз робиш?", "Qu'est-ce que tu es en train de faire ?", "Тривала дія в момент мовлення"),
        ],
        "Картки для запам'ятовування: Passé Récent і Présent Continu",
        "Натисніть на картку, щоб перевірити конструкцію:",
        "Натисніть для перекладу",
    )
    l2_cards_en = make_flip_cards(
        [
            ("I just arrived", "Je viens d'arriver", "venir de + infinitive"),
            ("He just called", "Il vient de téléphoner", "Recent past"),
            ("We just had lunch", "Nous venons de déjeuner", "venir de + infinitive"),
            ("I am working right now", "Je suis en train de travailler", "être en train de + infinitive"),
            ("She is cooking right now", "Elle est en train de cuisiner", "Action in progress"),
            ("What are you doing right now?", "Qu'est-ce que tu es en train de faire ?", "Present continuous"),
        ],
        "Flashcards: Passé Récent & Présent Continu",
        "Click a card to flip it and practice:",
        "Click to flip",
    )
    l2_cards_fr = make_flip_cards(
        [
            ("⏪ Action finie il y a 2 minutes", "Je viens d'arriver", "Venir (au présent) + de + infinitif"),
            ("📞 Il y a un instant (il)", "Il vient de téléphoner", "Passé récent"),
            ("🍽️ Il y a un instant (nous)", "Nous venons de manger", "Venons + de + infinitif"),
            ("▶️ Action en cours maintenant", "Je suis en train de travailler", "Être en train de + infinitif"),
            ("🍳 En ce moment précis (elle)", "Elle est en train de cuisiner", "Présent continu"),
            ("⏩ Rappel : action immédiate future", "Je vais partir", "Futur proche (aller + infinitif)"),
        ],
        "Cartes mémoire : Passé récent et présent continu",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 3. COMPLEX NEGATION (NE... JAMAIS, PLUS, RIEN, PERSONNE, QUE)
    # =========================================================================
    l3_cards_ru = make_flip_cards(
        [
            ("Я никогда не пью кофе", "Je ne bois jamais de café", "[нё... жамэ] — противоположность toujours/souvent"),
            ("Я больше не живу в Париже", "Je n'habite plus à Paris", "[нё... плю] — противоположность encore"),
            ("Я ничего не вижу", "Je ne vois rien", "[нё... рьен] — противоположность quelque chose"),
            ("Я никого не знаю здесь", "Je ne connais personne ici", "[нё... пэрсон] — противоположность quelqu'un"),
            ("У меня только 5 евро", "Je n'ai que 5 euros", "[нё... кё] = seulement (только)"),
            ("Я ничего не понял (Passé Composé)", "Je n'ai rien compris", "rien ДО причастия (но: Je n'ai vu personne!)"),
        ],
        "Карточки для запоминания: Сложные отрицания",
        "Нажмите на карточку, чтобы проверить форму:",
        "Нажмите для перевода",
    )
    l3_cards_uk = make_flip_cards(
        [
            ("Я ніколи не п'ю каву", "Je ne bois jamais de café", "[ньо... жаме] — антонім toujours/souvent"),
            ("Я більше не живу в Парижі", "Je n'habite plus à Paris", "[ньо... плю] — антонім encore"),
            ("Я нічого не бачу", "Je ne vois rien", "[ньо... р'єн] — антонім quelque chose"),
            ("Я нікого тут не знаю", "Je ne connais personne ici", "[ньо... персон] — антонім quelqu'un"),
            ("У мене лише 5 євро", "Je n'ai que 5 euros", "[ньо... кьо] = seulement (лише)"),
            ("Я нічого не зрозумів (Passé Composé)", "Je n'ai rien compris", "rien ДО дієприкметника (але: Je n'ai vu personne!)"),
        ],
        "Картки для запам'ятовування: Складні заперечення",
        "Натисніть на картку, щоб перевірити форму:",
        "Натисніть для перекладу",
    )
    l3_cards_en = make_flip_cards(
        [
            ("I never drink coffee", "Je ne bois jamais de café", "Opposite of toujours / souvent"),
            ("I no longer live in Paris", "Je n'habite plus à Paris", "Opposite of encore"),
            ("I see nothing / don't see anything", "Je ne vois rien", "Opposite of quelque chose"),
            ("I don't know anyone here", "Je ne connais personne ici", "Opposite of quelqu'un"),
            ("I only have 5 euros", "Je n'ai que 5 euros", "ne... que = only (seulement)"),
            ("I understood nothing (Passé Composé)", "Je n'ai rien compris", "rien BEFORE participle (vs. vu personne)"),
        ],
        "Flashcards: Complex Negations",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l3_cards_fr = make_flip_cards(
        [
            ("🚫 Contraire de « toujours / souvent »", "Ne... jamais", "Je ne bois jamais de café"),
            ("🚫 Contraire de « encore »", "Ne... plus", "Il ne travaille plus ici"),
            ("🚫 Contraire de « quelque chose »", "Ne... rien", "Je n'ai rien acheté"),
            ("🚫 Contraire de « quelqu'un »", "Ne... personne", "Je n'ai vu personne (après le participe !)"),
            ("🎯 Équivalent de « seulement »", "Ne... que", "Je n'ai que 5 euros"),
            ("⚠️ Jamais de « pas » avec eux !", "Ne... jamais (PAS *ne pas jamais)", "Ils remplacent « pas »"),
        ],
        "Cartes mémoire : Les négations complexes",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 4. RELATIVE PRONOUNS (QUI, QUE, OÙ)
    # =========================================================================
    l4_cards_ru = make_flip_cards(
        [
            ("Человек, который говорит (подлежащее)", "La personne qui parle", "QUI + ГЛАГОЛ"),
            ("Фильм, который я смотрю (дополнение)", "Le film que je regarde", "QUE + ПОДЛЕЖАЩЕЕ + ГЛАГОЛ"),
            ("Книга, которую он читает (перед гласной)", "Le livre qu'il lit", "que ➔ qu' перед гласной (qui НЕ сокращается!)"),
            ("Город, где я живу (место)", "La ville où j'habite", "OÙ = где / куда"),
            ("День, когда мы познакомились (время)", "Le jour où nous nous sommes rencontrés", "OÙ используется и для ВРЕМЕНИ!"),
            ("Кафе, которое находится рядом", "Le café qui est à côté", "QUI + глагол est"),
        ],
        "Карточки для запоминания: Qui, Que, Où",
        "Нажмите на карточку, чтобы проверить выбор местоимения:",
        "Нажмите для перевода",
    )
    l4_cards_uk = make_flip_cards(
        [
            ("Людина, яка говорить (підмет)", "La personne qui parle", "QUI + ДІЄСЛОВО"),
            ("Фільм, який я дивлюся (додаток)", "Le film que je regarde", "QUE + ПІДМЕТ + ДІЄСЛОВО"),
            ("Книга, яку він читає (перед голосною)", "Le livre qu'il lit", "que ➔ qu' (qui НЕ скорочується!)"),
            ("Місто, де я живу (місце)", "La ville où j'habite", "OÙ = де / куди"),
            ("День, коли ми познайомились (час)", "Le jour où nous nous sommes rencontrés", "OÙ вживається і для ЧАСУ!"),
            ("Кафе, яке знаходиться поруч", "Le café qui est à côté", "QUI + дієслово est"),
        ],
        "Картки для запам'ятовування: Qui, Que, Où",
        "Натисніть на картку, щоб перевірити вибір займенника:",
        "Натисніть для перекладу",
    )
    l4_cards_en = make_flip_cards(
        [
            ("The person who is speaking (subject)", "La personne qui parle", "QUI + VERB"),
            ("The movie that I'm watching (object)", "Le film que je regarde", "QUE + SUBJECT + VERB"),
            ("The book that he reads (before vowel)", "Le livre qu'il lit", "que ➔ qu' (qui NEVER elides!)"),
            ("The city where I live (place)", "La ville où j'habite", "OÙ = where"),
            ("The day when we met (time)", "Le jour où nous nous sommes rencontrés", "OÙ also replaces TIME!"),
            ("The café that is next door", "Le café qui est à côté", "QUI + verb est"),
        ],
        "Flashcards: Relative Pronouns (Qui, Que, Où)",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l4_cards_fr = make_flip_cards(
        [
            ("👤 Remplace le SUJET (+ verbe)", "La personne qui parle", "QUI est suivi d'un verbe (ne s'élide jamais !)"),
            ("🎬 Remplace le COD (+ sujet + verbe)", "Le film que je regarde", "QUE devient QU' devant une voyelle"),
            ("📖 Devant « il / elle / on »", "Le livre qu'il lit", "Élision obligatoire : qu'il"),
            ("📍 Remplace un LIEU", "La ville où j'habite", "La boulangerie où j'achète mon pain"),
            ("📅 Remplace un MOMENT", "Le jour où je suis arrivé", "L'année où... / Le moment où..."),
            ("☕ Chose en position de sujet", "Le café qui est sur la place", "QUI fonctionne pour personnes ET choses !"),
        ],
        "Cartes mémoire : Qui, Que, Où",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 5. TIME MARKERS (DEPUIS, PENDANT, IL Y A, DANS, POUR)
    # =========================================================================
    l5_cards_ru = make_flip_cards(
        [
            ("Я живу в Бельгии уже 2 года (до сих пор!)", "J'habite en Belgique depuis 2 ans", "DEPUIS + Présent (действие продолжается)"),
            ("Я жил там 2 года (завершено)", "J'ai habité là-bas pendant 2 ans", "PENDANT = в течение (ограниченный срок)"),
            ("Я приехал 3 дня назад", "Je suis arrivé il y a 3 jours", "IL Y A + срок = ... назад (Passé Composé)"),
            ("Поезд отправляется через 10 минут", "Le train part dans 10 minutes", "DANS + срок = через (будущее)"),
            ("Я уезжаю в отпуск на неделю (план)", "Je pars en vacances pour une semaine", "POUR = запланированный срок в будущем"),
            ("С понедельника / С 2022 года", "Depuis lundi / Depuis 2022", "DEPUIS + точка отсчёта или длительность"),
        ],
        "Карточки для запоминания: Предлоги времени",
        "Нажмите на карточку, чтобы проверить предлог:",
        "Нажмите для перевода",
    )
    l5_cards_uk = make_flip_cards(
        [
            ("Я живу в Бельгії вже 2 роки (досі!)", "J'habite en Belgique depuis 2 ans", "DEPUIS + Présent (дія триває)"),
            ("Я жив там 2 роки (завершено)", "J'ai habité là-bas pendant 2 ans", "PENDANT = протягом (обмежений термін)"),
            ("Я приїхав 3 дні тому", "Je suis arrivé il y a 3 jours", "IL Y A + термін = ... тому (Passé Composé)"),
            ("Поїзд вирушає через 10 хвилин", "Le train part dans 10 minutes", "DANS + термін = через (майбутнє)"),
            ("Я їду у відпустку на тиждень (план)", "Je pars en vacances pour une semaine", "POUR = запланований термін"),
            ("З понеділка / З 2022 року", "Depuis lundi / Depuis 2022", "DEPUIS + точка відліку або тривалість"),
        ],
        "Картки для запам'ятовування: Прийменники часу",
        "Натисніть на картку, щоб перевірити прийменник:",
        "Натисніть для перекладу",
    )
    l5_cards_en = make_flip_cards(
        [
            ("I've lived in Belgium for 2 years (still!)", "J'habite en Belgique depuis 2 ans", "DEPUIS + Present tense (ongoing)"),
            ("I lived there for 2 years (finished)", "J'ai habité là-bas pendant 2 ans", "PENDANT = bounded duration"),
            ("I arrived 3 days ago", "Je suis arrivé il y a 3 jours", "IL Y A + time = ago (Passé Composé)"),
            ("The train leaves in 10 minutes", "Le train part dans 10 minutes", "DANS + time = in (future)"),
            ("I'm going on holiday for a week (planned)", "Je pars en vacances pour une semaine", "POUR = intended future duration"),
            ("Since Monday / Since 2022", "Depuis lundi / Depuis 2022", "DEPUIS + starting point"),
        ],
        "Flashcards: Time Prepositions",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l5_cards_fr = make_flip_cards(
        [
            ("🔄 Action commencée dans le passé qui continue", "J'habite ici depuis 2 ans", "DEPUIS + Présent"),
            ("⏳ Durée limitée (passé, présent ou futur)", "J'ai étudié pendant 3 heures", "PENDANT + durée"),
            ("⏪ Moment précis dans le passé", "Je suis arrivé il y a 3 jours", "IL Y A + durée (Passé Composé)"),
            ("⏩ Moment précis dans le futur", "Le train part dans 10 minutes", "DANS + durée (Futur)"),
            ("🗓️ Durée prévue dans le futur", "Je pars pour une semaine", "POUR + durée prévue"),
            ("📅 Point de départ dans le passé", "Depuis lundi / Depuis 2022", "DEPUIS + date / moment"),
        ],
        "Cartes mémoire : Les marqueurs de temps",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 6. SAVOIR VS CONNAÎTRE & KEY 3RD-GROUP VERBS
    # =========================================================================
    l6_cards_ru = make_flip_cards(
        [
            ("Я умею плавать (навык + инфинитив)", "Je sais nager", "SAVOIR + инфинитив / факт"),
            ("Я знаю Брюссель (место / человек)", "Je connais Bruxelles", "CONNAÎTRE + существительное!"),
            ("Я говорю правду (dire)", "Je dis la vérité", "dire: je dis, nous disons, vous dites ⚠️"),
            ("Мы читаем / Мы пишем (lire / écrire)", "Nous lisons / Nous écrivons", "lire (lu), écrire (écrit)"),
            ("Я пью воду / Они пьют чай (boire)", "Je bois de l'eau / Ils boivent du thé", "boire: bois, buvons, boivent"),
            ("Я уезжаю завтра (partir)", "Je pars demain", "partir: je pars, nous partons, ils partent"),
        ],
        "Карточки для запоминания: Savoir, Connaître и 3-я группа",
        "Нажмите на карточку, чтобы проверить форму:",
        "Нажмите для перевода",
    )
    l6_cards_uk = make_flip_cards(
        [
            ("Я вмію плавати (навичка + інфінітив)", "Je sais nager", "SAVOIR + інфінітив / факт"),
            ("Я знаю Брюссель (місце / людина)", "Je connais Bruxelles", "CONNAÎTRE + іменник!"),
            ("Я кажу правду (dire)", "Je dis la vérité", "dire: je dis, nous disons, vous dites ⚠️"),
            ("Ми читаємо / Ми пишемо (lire / écrire)", "Nous lisons / Nous écrivons", "lire (lu), écrire (écrit)"),
            ("Я п'ю воду / Вони п'ють чай (boire)", "Je bois de l'eau / Ils boivent du thé", "boire: bois, buvons, boivent"),
            ("Я їду завтра (partir)", "Je pars demain", "partir: je pars, nous partons, ils partent"),
        ],
        "Картки для запам'ятовування: Savoir, Connaître та 3-тя група",
        "Натисніть на картку, щоб перевірити форму:",
        "Натисніть для перекладу",
    )
    l6_cards_en = make_flip_cards(
        [
            ("I know how to swim (skill + infinitive)", "Je sais nager", "SAVOIR + infinitive / clause"),
            ("I know Brussels (place / person)", "Je connais Bruxelles", "CONNAÎTRE + noun!"),
            ("I tell the truth (dire)", "Je dis la vérité", "Watch out: vous dites! ⚠️"),
            ("We read / We write (lire / écrire)", "Nous lisons / Nous écrivons", "lire (lu), écrire (écrit)"),
            ("I drink water / They drink tea (boire)", "Je bois de l'eau / Ils boivent du thé", "boire: bois, buvons, boivent"),
            ("I'm leaving tomorrow (partir)", "Je pars demain", "partir: pars, partons, partent"),
        ],
        "Flashcards: Savoir vs. Connaître & 3rd Group",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l6_cards_fr = make_flip_cards(
        [
            ("💡 Savoir-faire ou fait (+ infinitif / que)", "Je sais nager / Je sais qu'il vient", "SAVOIR + verbe ou phrase"),
            ("🗺️ Personne, lieu, œuvre (+ nom)", "Je connais Bruxelles / Je connais Paul", "CONNAÎTRE + nom uniquement"),
            ("🗣️ DIRE (attention à « vous » !)", "Je dis, nous disons, vous dites ⚠️", "Participe passé : dit"),
            ("📚 LIRE et ÉCRIRE", "Je lis / Nous lisons — J'écris / Nous écrivons", "Participe passé : lu / écrit"),
            ("🥤 BOIRE", "Je bois, nous buvons, ils boivent", "Participe passé : bu"),
            ("🧳 PARTIR / SORTIR / DORMIR", "Je pars, je sors, je dors", "Nous partons, sortons, dormons"),
        ],
        "Cartes mémoire : Savoir, connaître et 3e groupe",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    lessons_data = [
        # =====================================================================
        # LESSON 1: COMPARATIF & SUPERLATIF
        # =====================================================================
        {
            "topic": t_grammar,
            "order": 45,
            "data_lesson_id": "lesson-comparatif-superlatif",
            "title_uk": "⚖️ Ступені порівняння (Le Comparatif et le Superlatif)",
            "title_ru": "⚖️ Степени сравнения (Le Comparatif et le Superlatif)",
            "title_en": "⚖️ Comparatives & Superlatives (Le Comparatif et le Superlatif)",
            "title_fr": "⚖️ Le Comparatif et le Superlatif",
            "content_html_ru": f"""
            <h2>Как сравнивать предметы, людей и качества (уровень A2)</h2>
            <p>Чтобы сравнить два города, цены в магазине или описать «самое лучшее место», нужны <strong>Le Comparatif</strong> (сравнительная степень) и <strong>Le Superlatif</strong> (превосходная степень).</p>

            <h3>1. ⚖️ Сравнительная степень (Le Comparatif)</h3>
            <div class="conjugation-grid">
                <div><strong>С прилагательным / наречием</strong><br>
                    ➕ <strong>plus</strong> + прил. + <strong>que</strong> (более... чем)<br>
                    ➖ <strong>moins</strong> + прил. + <strong>que</strong> (менее... чем)<br>
                    🟰 <strong>aussi</strong> + прил. + <strong>que</strong> (такой же... как)<br>
                    <em>Le train est <strong>plus rapide que</strong> le bus.</em>
                </div>
                <div><strong>С существительным (количество)</strong><br>
                    ➕ <strong>plus de</strong> + сущ. + <strong>que</strong><br>
                    ➖ <strong>moins de</strong> + сущ. + <strong>que</strong><br>
                    🟰 <strong>autant de</strong> + сущ. + <strong>que</strong><br>
                    <em>Il y a <strong>plus de</strong> cafés à Bruxelles.</em>
                </div>
            </div>

            <h3>2. 🏆 Превосходная степень (Le Superlatif)</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Формула: le / la / les + plus (moins) + прилагательное</div>
                <div class="callout-content">
                    <ul>
                        <li><em>Bruges est <strong>la plus belle</strong> ville de Flandre.</em> (Брюгге — самый красивый город Фландрии.)</li>
                        <li><em>C'est le restaurant <strong>le moins cher</strong> du quartier.</em> (Это самый дешёвый ресторан в районе.)</li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ 2 главных исключения (обязательно на DELF A2!)</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>bon (хороший) ➔ meilleur(e) / le(la) meilleur(e)</strong> (НИКОГДА не <em>*plus bon</em>!):<br>
                        <em>Ce chocolat est <strong>meilleur que</strong> l'autre. C'est <strong>le meilleur</strong> !</em></li>
                        <li><strong>bien (хорошо) ➔ mieux / le mieux</strong> (НИКОГДА не <em>*plus bien</em>!):<br>
                        <em>Tu parles français <strong>mieux que</strong> moi.</em></li>
                    </ul>
                </div>
            </div>
            {l1_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Як порівнювати предмети, людей і якості (рівень A2)</h2>
            <p>Щоб порівняти два міста, ціни чи назвати «найкраще місце», потрібні <strong>Le Comparatif</strong> та <strong>Le Superlatif</strong>.</p>

            <h3>1. ⚖️ Вищий ступінь (Le Comparatif)</h3>
            <div class="conjugation-grid">
                <div><strong>З прикметником / прислівником</strong><br>
                    ➕ <strong>plus</strong> + прикм. + <strong>que</strong><br>
                    ➖ <strong>moins</strong> + прикм. + <strong>que</strong><br>
                    🟰 <strong>aussi</strong> + прикм. + <strong>que</strong><br>
                    <em>Le train est <strong>plus rapide que</strong> le bus.</em>
                </div>
                <div><strong>З іменником (кількість)</strong><br>
                    ➕ <strong>plus de</strong> + ім. + <strong>que</strong><br>
                    ➖ <strong>moins de</strong> + ім. + <strong>que</strong><br>
                    🟰 <strong>autant de</strong> + ім. + <strong>que</strong><br>
                    <em>Il y a <strong>plus de</strong> cafés à Bruxelles.</em>
                </div>
            </div>

            <h3>2. 🏆 Найвищий ступінь (Le Superlatif)</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Формула: le / la / les + plus (moins) + прикметник</div>
                <div class="callout-content">
                    <ul>
                        <li><em>Bruges est <strong>la plus belle</strong> ville de Flandre.</em></li>
                        <li><em>C'est le restaurant <strong>le moins cher</strong> du quartier.</em></li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ 2 головні винятки!</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>bon ➔ meilleur(e) / le meilleur</strong> (НЕ <em>*plus bon</em>!): <em>Ce chocolat est <strong>meilleur</strong>.</em></li>
                        <li><strong>bien ➔ mieux / le mieux</strong> (НЕ <em>*plus bien</em>!): <em>Tu parles <strong>mieux</strong> français.</em></li>
                    </ul>
                </div>
            </div>
            {l1_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Comparing People, Places & Things (CEFR A2)</h2>
            <h3>1. ⚖️ Comparatives (Le Comparatif)</h3>
            <div class="conjugation-grid">
                <div><strong>With adjectives / adverbs</strong><br>
                    ➕ <strong>plus</strong> ... <strong>que</strong> (more ... than)<br>
                    ➖ <strong>moins</strong> ... <strong>que</strong> (less ... than)<br>
                    🟰 <strong>aussi</strong> ... <strong>que</strong> (as ... as)<br>
                    <em>Le train est <strong>plus rapide que</strong> le bus.</em>
                </div>
                <div><strong>With nouns (quantity)</strong><br>
                    ➕ <strong>plus de</strong> ... <strong>que</strong><br>
                    ➖ <strong>moins de</strong> ... <strong>que</strong><br>
                    🟰 <strong>autant de</strong> ... <strong>que</strong><br>
                    <em>Il y a <strong>plus de</strong> cafés à Bruxelles.</em>
                </div>
            </div>

            <h3>2. 🏆 Superlatives (Le Superlatif)</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Formula: le / la / les + plus (moins) + adjective</div>
                <div class="callout-content">
                    <p><em>Bruges est <strong>la plus belle</strong> ville. C'est le restaurant <strong>le moins cher</strong> du quartier.</em></p>
                </div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ 2 Must-Know Irregulars!</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>bon (good) ➔ meilleur(e) / le meilleur</strong> (NEVER <em>*plus bon</em>!).</li>
                        <li><strong>bien (well) ➔ mieux / le mieux</strong> (NEVER <em>*plus bien</em>!).</li>
                    </ul>
                </div>
            </div>
            {l1_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Le Comparatif et le Superlatif</h2>
            <div class="conjugation-grid">
                <div><strong>Comparatif (adjectif)</strong><br><em>plus / moins / aussi + adj. + que</em><br>Le train est plus rapide que le bus.</div>
                <div><strong>Comparatif (nom)</strong><br><em>plus de / moins de / autant de + nom + que</em><br>J'ai autant de livres que toi.</div>
            </div>
            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Irréguliers : BON ➔ MEILLEUR, BIEN ➔ MIEUX</div>
                <div class="callout-content">
                    <p>On ne dit jamais <em>*plus bon</em> ni <em>*plus bien</em> : <em>Ce gâteau est <strong>meilleur</strong>. Il chante <strong>mieux</strong>.</em></p>
                </div>
            </div>
            {l1_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильное предложение: «Этот шоколад лучше того»:",
                    "text_uk": "Оберіть правильне речення: «Цей шоколад кращий за той»:",
                    "text_en": "Choose the correct sentence for 'This chocolate is better than that one':",
                    "text_fr": "Quelle phrase est correcte ?",
                    "choices": [
                        ("Ce chocolat est meilleur que l'autre.", "Ce chocolat est meilleur que l'autre.", "Ce chocolat est meilleur que l'autre.", "Ce chocolat est meilleur que l'autre.", True),
                        ("Ce chocolat est plus bon que l'autre.", "Ce chocolat est plus bon que l'autre.", "Ce chocolat est plus bon que l'autre.", "Ce chocolat est plus bon que l'autre.", False),
                        ("Ce chocolat est mieux que l'autre.", "Ce chocolat est mieux que l'autre.", "Ce chocolat est mieux que l'autre.", "Ce chocolat est mieux que l'autre.", False),
                        ("Ce chocolat est aussi meilleur que l'autre.", "Ce chocolat est aussi meilleur que l'autre.", "Ce chocolat est aussi meilleur que l'autre.", "Ce chocolat est aussi meilleur que l'autre.", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск (наречие): « Elle parle français ___ que moi. »",
                    "text_uk": "Заповніть пропуск (прислівник): « Elle parle français ___ que moi. »",
                    "text_en": "Fill in the blank (adverb): 'Elle parle français ___ que moi.'",
                    "text_fr": "Complétez : « Elle parle français ___ que moi. »",
                    "choices": [
                        ("mieux", "mieux", "mieux", "mieux", True),
                        ("plus bien", "plus bien", "plus bien", "plus bien", False),
                        ("meilleure", "meilleure", "meilleure", "meilleure", False),
                        ("bon", "bon", "bon", "bon", False),
                    ],
                },
                {
                    "text_ru": "Как сравнить количество существительных: «У меня столько же друзей, сколько у тебя»?",
                    "text_uk": "Як порівняти кількість іменників: «У мене стільки ж друзів, скільки в тебе»?",
                    "text_en": "How do you say 'I have as many friends as you'?",
                    "text_fr": "Complétez (égalité avec un nom) : « J'ai ___ amis que toi. »",
                    "choices": [
                        ("autant d'", "autant d'", "autant d'", "autant d'", True),
                        ("aussi d'", "aussi d'", "aussi d'", "aussi d'", False),
                        ("aussi", "aussi", "aussi", "aussi", False),
                        ("plus", "plus", "plus", "plus", False),
                    ],
                },
                {
                    "text_ru": "Выберите правильную превосходную степень: «Самый красивый город»:",
                    "text_uk": "Оберіть правильний найвищий ступінь: «Найкрасивіше місто»:",
                    "text_en": "Choose the correct superlative for 'the most beautiful city':",
                    "text_fr": "Complétez : « Bruges est ___ ville. »",
                    "choices": [
                        ("la plus belle", "la plus belle", "la plus belle", "la plus belle", True),
                        ("le plus belle", "le plus belle", "le plus belle", "le plus belle", False),
                        ("la plus beau", "la plus beau", "la plus beau", "la plus beau", False),
                        ("plus belle", "plus belle", "plus belle", "plus belle", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 2: PASSÉ RÉCENT & PRÉSENT CONTINU
        # =====================================================================
        {
            "topic": t_verbs,
            "order": 16,
            "data_lesson_id": "lesson-passe-recent-present-continu",
            "title_uk": "⏱️ Недавній минулий (Passé Récent) та Тривалий теперішній (Présent Continu)",
            "title_ru": "⏱️ Ближайшее прошедшее (Passé Récent) и Длительное настоящее (Présent Continu)",
            "title_en": "⏱️ Recent Past (Passé Récent) & Present Continuous (Présent Continu)",
            "title_fr": "⏱️ Le Passé Récent et le Présent Continu",
            "content_html_ru": f"""
            <h2>Три «моментальных» времени живой французской речи</h2>
            <p>Вместе с уже знакомым <strong>Futur Proche</strong> (<em>aller + инфинитив</em>) эти две конструкции позволяют точно описать то, что <strong>только что случилось</strong>, и то, что происходит <strong>прямо сейчас</strong>.</p>

            <h3>1. ⏪ Le Passé Récent («только что...»)</h3>
            <div style="background:rgba(59,130,246,0.08); padding:14px; border-radius:12px; border:1px solid rgba(59,130,246,0.25); text-align:center; margin:14px 0;">
                <strong style="font-size:1.15rem; color:var(--accent-blue);">VENIR (в Présent) + DE (D') + Инфинитив</strong>
            </div>
            <div class="conjugation-grid">
                <div><strong>Je viens de</strong> finir. (Я только что закончил.)</div>
                <div><strong>Tu viens d'</strong>arriver. (Ты только что приехал.)</div>
                <div><strong>Il/Elle vient de</strong> partir. (Он/она только что ушёл/ушла.)</div>
                <div><strong>Nous venons de</strong> manger. (Мы только что поели.)</div>
                <div><strong>Vous venez de</strong> téléphoner.</div>
                <div><strong>Ils/Elles viennent de</strong> rentrer.</div>
            </div>

            <h3>2. ▶️ Le Présent Continu («прямо сейчас в процессе...»)</h3>
            <div style="background:rgba(16,185,129,0.08); padding:14px; border-radius:12px; border:1px solid rgba(16,185,129,0.25); text-align:center; margin:14px 0;">
                <strong style="font-size:1.15rem; color:var(--accent-green);">ÊTRE (в Présent) + EN TRAIN DE (D') + Инфинитив</strong>
            </div>
            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Удобная шпаргалка «Прошлое — Сейчас — Будущее»</div>
                <div class="callout-content">
                    <ul>
                        <li>⏪ <strong>Je viens de</strong> prendre un café. (Я только что выпил кофе.)</li>
                        <li>▶️ <strong>Je suis en train de</strong> prendre un café. (Я прямо сейчас пью кофе.)</li>
                        <li>⏩ <strong>Je vais</strong> prendre un café. (Я сейчас пойду выпью кофе.)</li>
                    </ul>
                </div>
            </div>
            {l2_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Три «моментальні» часи живої французької мови</h2>
            <p>Разом із <strong>Futur Proche</strong> (<em>aller + інфінітив</em>) ці дві конструкції точно передають дію, яка <strong>щойно відбулася</strong>, та дію, що триває <strong>прямо зараз</strong>.</p>

            <h3>1. ⏪ Le Passé Récent («щойно...»)</h3>
            <div style="background:rgba(59,130,246,0.08); padding:14px; border-radius:12px; border:1px solid rgba(59,130,246,0.25); text-align:center; margin:14px 0;">
                <strong style="font-size:1.15rem; color:var(--accent-blue);">VENIR (у Présent) + DE (D') + Інфінітив</strong>
            </div>
            <div class="conjugation-grid">
                <div><strong>Je viens de</strong> finir.</div>
                <div><strong>Tu viens d'</strong>arriver.</div>
                <div><strong>Il/Elle vient de</strong> partir.</div>
                <div><strong>Nous venons de</strong> manger.</div>
                <div><strong>Vous venez de</strong> téléphoner.</div>
                <div><strong>Ils/Elles viennent de</strong> rentrer.</div>
            </div>

            <h3>2. ▶️ Le Présent Continu («прямо зараз у процесі...»)</h3>
            <div style="background:rgba(16,185,129,0.08); padding:14px; border-radius:12px; border:1px solid rgba(16,185,129,0.25); text-align:center; margin:14px 0;">
                <strong style="font-size:1.15rem; color:var(--accent-green);">ÊTRE (у Présent) + EN TRAIN DE (D') + Інфінітив</strong>
            </div>
            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Шпаргалка «Щойно — Зараз — Незабаром»</div>
                <div class="callout-content">
                    <ul>
                        <li>⏪ <strong>Je viens de</strong> prendre un café.</li>
                        <li>▶️ <strong>Je suis en train de</strong> prendre un café.</li>
                        <li>⏩ <strong>Je vais</strong> prendre un café.</li>
                    </ul>
                </div>
            </div>
            {l2_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Three Immediate Tenses of Everyday French</h2>
            <p>Together with <strong>Futur Proche</strong> (<em>aller + infinitive</em>), these two structures express what <strong>just happened</strong> and what is happening <strong>right this moment</strong>.</p>

            <h3>1. ⏪ Le Passé Récent ("just did...")</h3>
            <p><strong>Formula:</strong> <code>VENIR (present) + DE (D') + Infinitive</code></p>
            <ul>
                <li><em>Je <strong>viens d'</strong>arriver à Bruxelles.</em> (I just arrived in Brussels.)</li>
                <li><em>Nous <strong>venons de</strong> finir le projet.</em> (We just finished the project.)</li>
            </ul>

            <h3>2. ▶️ Le Présent Continu ("in the middle of doing...")</h3>
            <p><strong>Formula:</strong> <code>ÊTRE (present) + EN TRAIN DE (D') + Infinitive</code></p>
            <ul>
                <li><em>Je <strong>suis en train de</strong> travailler.</em> (I'm working right now.)</li>
                <li><em>Elle <strong>est en train de</strong> cuisiner.</em> (She's cooking right now.)</li>
            </ul>
            {l2_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Le Passé Récent et le Présent Continu</h2>
            <div class="conjugation-grid">
                <div><strong>⏪ Passé récent</strong><br><em>Venir (au présent) + de / d' + infinitif</em><br>Je viens d'arriver. Il vient de partir.</div>
                <div><strong>▶️ Présent continu</strong><br><em>Être (au présent) + en train de / d' + infinitif</em><br>Je suis en train de lire.</div>
            </div>
            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Les 3 temps proches</div>
                <div class="callout-content">
                    <p>⏪ <em>Je viens de manger</em> → ▶️ <em>Je suis en train de manger</em> → ⏩ <em>Je vais manger</em>.</p>
                </div>
            </div>
            {l2_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Как сказать «Поезд только что ушёл»?",
                    "text_uk": "Як сказати «Поїзд щойно вирушив»?",
                    "text_en": "How do you say 'The train just left'?",
                    "text_fr": "Complétez au passé récent : « Le train ___ partir. »",
                    "choices": [
                        ("vient de", "vient de", "vient de", "vient de", True),
                        ("va de", "va de", "va de", "va de", False),
                        ("est en train de", "est en train de", "est en train de", "est en train de", False),
                        ("vient à", "vient à", "vient à", "vient à", False),
                    ],
                },
                {
                    "text_ru": "Как сказать «Я прямо сейчас готовлю ужин»?",
                    "text_uk": "Як сказати «Я прямо зараз готую вечерю»?",
                    "text_en": "How do you say 'I am cooking dinner right now'?",
                    "text_fr": "Complétez au présent continu : « Je ___ préparer le dîner. »",
                    "choices": [
                        ("suis en train de", "suis en train de", "suis en train de", "suis en train de", True),
                        ("viens de", "viens de", "viens de", "viens de", False),
                        ("ai en train de", "ai en train de", "ai en train de", "ai en train de", False),
                        ("vais en train de", "vais en train de", "vais en train de", "vais en train de", False),
                    ],
                },
                {
                    "text_ru": "Выберите правильную форму для «Они только что вернулись»:",
                    "text_uk": "Оберіть правильну форму для «Вони щойно повернулися»:",
                    "text_en": "Choose the right form for 'They just came back':",
                    "text_fr": "Complétez : « Ils ___ rentrer. »",
                    "choices": [
                        ("viennent de", "viennent de", "viennent de", "viennent de", True),
                        ("venons de", "venons de", "venons de", "venons de", False),
                        ("vient de", "vient de", "vient de", "vient de", False),
                        ("sont de", "sont de", "sont de", "sont de", False),
                    ],
                },
                {
                    "text_ru": "Перед глаголом на гласную (« arriver ») как пишется « Je viens ___ arriver »?",
                    "text_uk": "Перед дієсловом на голосну (« arriver ») як пишеться « Je viens ___ arriver »?",
                    "text_en": "Before a vowel ('arriver'), how do you write 'Je viens ___ arriver'?",
                    "text_fr": "Complétez : « Je viens ___ arriver. »",
                    "choices": [
                        ("d' (Je viens d'arriver)", "d' (Je viens d'arriver)", "d' (Je viens d'arriver)", "d' (Je viens d'arriver)", True),
                        ("de (Je viens de arriver)", "de (Je viens de arriver)", "de (Je viens de arriver)", "de (Je viens de arriver)", False),
                        ("à (Je viens à arriver)", "à (Je viens à arriver)", "à (Je viens à arriver)", "à (Je viens à arriver)", False),
                        ("du (Je viens du arriver)", "du (Je viens du arriver)", "du (Je viens du arriver)", "du (Je viens du arriver)", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 3: COMPLEX NEGATION
        # =====================================================================
        {
            "topic": t_grammar,
            "order": 8,
            "data_lesson_id": "lesson-complex-negation",
            "title_uk": "🚫 Складні заперечення (Ne... jamais, plus, rien, personne, que)",
            "title_ru": "🚫 Сложные отрицания (Ne... jamais, plus, rien, personne, que)",
            "title_en": "🚫 Complex Negations (Ne... jamais, plus, rien, personne, que)",
            "title_fr": "🚫 Les négations complexes (jamais, plus, rien, personne, que)",
            "content_html_ru": f"""
            <h2>Отрицание уровня A2: «никогда», «больше не», «ничего», «никого», «только»</h2>
            <p>В сложных отрицаниях слово <strong>pas исчезает</strong> — вместо него ставится нужное отрицательное слово!</p>

            <h3>1. 📊 Пары «Утверждение ↔ Отрицание»</h3>
            <div class="conjugation-grid">
                <div><strong>toujours / souvent / parfois</strong><br>➔ <strong>ne ... jamais</strong> (никогда)<br><em>Je ne fume jamais.</em></div>
                <div><strong>encore</strong> (ещё / всё ещё)<br>➔ <strong>ne ... plus</strong> (больше не)<br><em>Il n'habite plus ici.</em></div>
                <div><strong>quelque chose / tout</strong><br>➔ <strong>ne ... rien</strong> (ничего)<br><em>Je ne vois rien.</em></div>
                <div><strong>quelqu'un / tout le monde</strong><br>➔ <strong>ne ... personne</strong> (никого)<br><em>Je ne connais personne.</em></div>
                <div><strong>seulement</strong> (только)<br>➔ <strong>ne ... que</strong> (только / лишь)<br><em>Je n'ai que 5 euros.</em></div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Порядок слов в Passé Composé — важная тонкость A2!</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>jamais, plus, rien</strong> стоят <strong>МЕЖДУ</strong> вспомогательным глаголом и причастием:<br>
                        <em>Je n'ai <strong>jamais</strong> visité Gand. / Je n'ai <strong>rien</strong> compris.</em></li>
                        <li><strong>personne</strong> стоит <strong>ПОСЛЕ</strong> причастия:<br>
                        <em>Je n'ai vu <strong>personne</strong>.</em> (Я никого не видел.)</li>
                    </ul>
                </div>
            </div>
            {l3_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Заперечення рівня A2: «ніколи», «більше не», «нічого», «нікого», «лише»</h2>
            <p>У складних запереченнях слово <strong>pas зникає</strong> — замість нього ставиться потрібне заперечне слово!</p>

            <h3>1. 📊 Пари «Ствердження ↔ Заперечення»</h3>
            <div class="conjugation-grid">
                <div><strong>toujours / souvent</strong><br>➔ <strong>ne ... jamais</strong> (ніколи)</div>
                <div><strong>encore</strong><br>➔ <strong>ne ... plus</strong> (більше не)</div>
                <div><strong>quelque chose</strong><br>➔ <strong>ne ... rien</strong> (нічого)</div>
                <div><strong>quelqu'un</strong><br>➔ <strong>ne ... personne</strong> (нікого)</div>
                <div><strong>seulement</strong><br>➔ <strong>ne ... que</strong> (лише / тільки)</div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Порядок слів у Passé Composé!</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>jamais, plus, rien</strong> — <strong>МІЖ</strong> допоміжним дієсловом і дієприкметником: <em>Je n'ai <strong>rien</strong> compris.</em></li>
                        <li><strong>personne</strong> — <strong>ПІСЛЯ</strong> дієприкметника: <em>Je n'ai vu <strong>personne</strong>.</em></li>
                    </ul>
                </div>
            </div>
            {l3_cards_uk}
            """,
            "content_html_en": f"""
            <h2>A2 Negations: Never, No Longer, Nothing, Nobody, Only</h2>
            <p>In French complex negations, <strong>pas is replaced</strong> (never use <em>pas</em> together with <em>jamais / plus / rien / personne</em>!).</p>

            <div class="conjugation-grid">
                <div><strong>toujours / souvent</strong> ➔ <strong>ne ... jamais</strong> (never)</div>
                <div><strong>encore</strong> ➔ <strong>ne ... plus</strong> (no longer)</div>
                <div><strong>quelque chose</strong> ➔ <strong>ne ... rien</strong> (nothing)</div>
                <div><strong>quelqu'un</strong> ➔ <strong>ne ... personne</strong> (nobody)</div>
                <div><strong>seulement</strong> ➔ <strong>ne ... que</strong> (only)</div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Word Order in Passé Composé!</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>jamais, plus, rien</strong> go <strong>BEFORE</strong> the past participle: <em>Je n'ai <strong>rien</strong> compris.</em></li>
                        <li><strong>personne</strong> goes <strong>AFTER</strong> the past participle: <em>Je n'ai vu <strong>personne</strong>.</em></li>
                    </ul>
                </div>
            </div>
            {l3_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Les négations complexes (A2)</h2>
            <p>Ces mots remplacent <strong>pas</strong> (on ne les combine jamais avec « pas »).</p>
            <div class="conjugation-grid">
                <div><em>toujours / souvent</em> ➔ <strong>ne... jamais</strong></div>
                <div><em>encore</em> ➔ <strong>ne... plus</strong></div>
                <div><em>quelque chose</em> ➔ <strong>ne... rien</strong></div>
                <div><em>quelqu'un</em> ➔ <strong>ne... personne</strong></div>
                <div><em>seulement</em> ➔ <strong>ne... que</strong></div>
            </div>
            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Au Passé Composé</div>
                <div class="callout-content">
                    <p><em>Je n'ai <strong>rien</strong> vu</em> / <em>Je n'ai <strong>jamais</strong> voyagé</em> — mais : <em>Je n'ai vu <strong>personne</strong></em> !</p>
                </div>
            </div>
            {l3_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Ответьте отрицательно на вопрос « Tu habites encore à Lyon ? »:",
                    "text_uk": "Дайте заперечну відповідь на питання « Tu habites encore à Lyon ? »:",
                    "text_en": "Answer negatively to 'Tu habites encore à Lyon ?':",
                    "text_fr": "Répondez négativement à « Tu habites encore à Lyon ? » :",
                    "choices": [
                        ("Non, je n'habite plus à Lyon.", "Non, je n'habite plus à Lyon.", "Non, je n'habite plus à Lyon.", "Non, je n'habite plus à Lyon.", True),
                        ("Non, je n'habite pas plus à Lyon.", "Non, je n'habite pas plus à Lyon.", "Non, je n'habite pas plus à Lyon.", "Non, je n'habite pas plus à Lyon.", False),
                        ("Non, je n'habite rien à Lyon.", "Non, je n'habite rien à Lyon.", "Non, je n'habite rien à Lyon.", "Non, je n'habite rien à Lyon.", False),
                        ("Non, je n'habite personne à Lyon.", "Non, je n'habite personne à Lyon.", "Non, je n'habite personne à Lyon.", "Non, je n'habite personne à Lyon.", False),
                    ],
                },
                {
                    "text_ru": "Как правильно сказать в Passé Composé: «Я никого не видел»?",
                    "text_uk": "Як правильно сказати у Passé Composé: «Я нікого не бачив»?",
                    "text_en": "How do you say 'I saw nobody' in Passé Composé?",
                    "text_fr": "Quelle phrase au passé composé est correcte ?",
                    "choices": [
                        ("Je n'ai vu personne.", "Je n'ai vu personne.", "Je n'ai vu personne.", "Je n'ai vu personne.", True),
                        ("Je n'ai personne vu.", "Je n'ai personne vu.", "Je n'ai personne vu.", "Je n'ai personne vu.", False),
                        ("Je n'ai pas vu personne.", "Je n'ai pas vu personne.", "Je n'ai pas vu personne.", "Je n'ai pas vu personne.", False),
                        ("Je ne suis vu personne.", "Je ne suis vu personne.", "Je ne suis vu personne.", "Je ne suis vu personne.", False),
                    ],
                },
                {
                    "text_ru": "Как правильно сказать в Passé Composé: «Я ничего не купил»?",
                    "text_uk": "Як правильно сказати у Passé Composé: «Я нічого не купив»?",
                    "text_en": "How do you say 'I bought nothing' in Passé Composé?",
                    "text_fr": "Quelle phrase au passé composé est correcte ?",
                    "choices": [
                        ("Je n'ai rien acheté.", "Je n'ai rien acheté.", "Je n'ai rien acheté.", "Je n'ai rien acheté.", True),
                        ("Je n'ai acheté rien.", "Je n'ai acheté rien.", "Je n'ai acheté rien.", "Je n'ai acheté rien.", False),
                        ("Je n'ai pas rien acheté.", "Je n'ai pas rien acheté.", "Je n'ai pas rien acheté.", "Je n'ai pas rien acheté.", False),
                        ("Je ne rien ai acheté.", "Je ne rien ai acheté.", "Je ne rien ai acheté.", "Je ne rien ai acheté.", False),
                    ],
                },
                {
                    "text_ru": "Что означает фраза « Je n'ai que 10 minutes »?",
                    "text_uk": "Що означає фраза « Je n'ai que 10 minutes »?",
                    "text_en": "What does 'Je n'ai que 10 minutes' mean?",
                    "text_fr": "Que signifie « Je n'ai que 10 minutes » ?",
                    "choices": [
                        ("У меня есть только 10 минут", "У мене є лише 10 хвилин", "I only have 10 minutes", "J'ai seulement 10 minutes", True),
                        ("У меня нет 10 минут", "У мене немає 10 хвилин", "I don't have 10 minutes", "Je n'ai pas 10 minutes", False),
                        ("У меня больше 10 минут", "У мене більше 10 хвилин", "I have more than 10 minutes", "J'ai plus de 10 minutes", False),
                        ("У меня никогда нет 10 минут", "У мене ніколи немає 10 хвилин", "I never have 10 minutes", "Je n'ai jamais 10 minutes", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 4: RELATIVE PRONOUNS (QUI, QUE, OÙ)
        # =====================================================================
        {
            "topic": t_grammar,
            "order": 46,
            "data_lesson_id": "lesson-relatifs-qui-que-ou",
            "title_uk": "🔗 Відносні займенники (Qui, Que, Où)",
            "title_ru": "🔗 Относительные местоимения (Qui, Que, Où)",
            "title_en": "🔗 Relative Pronouns (Qui, Que, Où)",
            "title_fr": "🔗 Les pronoms relatifs simples (Qui, Que, Où)",
            "content_html_ru": f"""
            <h2>Как соединять фразы без повторов: QUI, QUE, OÙ</h2>
            <p>На уровне A2 вместо двух коротких фраз (<em>J'ai un ami. Il habite à Namur.</em>) мы строим одну красивую фразу: <em>J'ai un ami <strong>qui</strong> habite à Namur.</em></p>

            <h3>1. 🧭 Простая схема выбора (100% точность!)</h3>
            <div class="conjugation-grid">
                <div><strong>QUI</strong> (+ сразу <strong>ГЛАГОЛ</strong>)<br>Заменяет подлежащее (кто/что делает):<br><em>C'est un café <strong>qui est</strong> très calme.</em><br><em>La femme <strong>qui parle</strong> est ma prof.</em></div>
                <div><strong>QUE / QU'</strong> (+ <strong>ПОДЛЕЖАЩЕЕ</strong> + глагол)<br>Заменяет прямое дополнение (кого/что):<br><em>Le film <strong>que je</strong> regarde est génial.</em><br><em>Le livre <strong>qu'il</strong> lit est intéressant.</em></div>
                <div><strong>OÙ</strong> (место ИЛИ время)<br>«Где / куда / когда»:<br><em>La ville <strong>où</strong> j'habite.</em><br><em>Le jour <strong>où</strong> je suis arrivé.</em></div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Главная ловушка: элизия!</div>
                <div class="callout-content">
                    <p><strong>QUE</strong> сокращается перед гласной: <em>qu'il, qu'elle, qu'on</em>.<br>
                    <strong>QUI</strong> <strong>НИКОГДА не сокращается!</strong> Пишем <em>qui aime, qui habite</em> (НИКОГДА не <em>*qu'habite</em>).</p>
                </div>
            </div>
            {l4_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Як поєднувати речення без повторів: QUI, QUE, OÙ</h2>
            <p>На рівні A2 замість двох коротких фраз будуємо одну: <em>J'ai un ami <strong>qui</strong> habite à Namur.</em></p>

            <h3>1. 🧭 Проста схема вибору</h3>
            <div class="conjugation-grid">
                <div><strong>QUI</strong> (+ одразу <strong>ДІЄСЛОВО</strong>)<br>Замінює підмет:<br><em>C'est un café <strong>qui est</strong> très calme.</em></div>
                <div><strong>QUE / QU'</strong> (+ <strong>ПІДМЕТ</strong> + дієслово)<br>Замінює прямий додаток:<br><em>Le film <strong>que je</strong> regarde est génial.</em><br><em>Le livre <strong>qu'il</strong> lit.</em></div>
                <div><strong>OÙ</strong> (місце АБО час)<br>«Де / куди / коли»:<br><em>La ville <strong>où</strong> j'habite.</em><br><em>Le jour <strong>où</strong> je suis arrivé.</em></div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Головна пастка: елізія!</div>
                <div class="callout-content">
                    <p><strong>QUE</strong> скорочується до <strong>qu'</strong> перед голосною (<em>qu'il, qu'elle</em>).<br>
                    <strong>QUI</strong> <strong>НІКОЛИ не скорочується!</strong> Тільки <em>qui habite, qui aime</em>.</p>
                </div>
            </div>
            {l4_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Connecting Ideas Smoothly: QUI, QUE, OÙ</h2>
            <div class="conjugation-grid">
                <div><strong>QUI</strong> (+ <strong>VERB</strong> directly)<br>Subject (people OR things):<br><em>Le café <strong>qui est</strong> à côté.</em></div>
                <div><strong>QUE / QU'</strong> (+ <strong>SUBJECT</strong> + verb)<br>Direct object:<br><em>Le film <strong>que je</strong> regarde. / Le livre <strong>qu'il</strong> lit.</em></div>
                <div><strong>OÙ</strong> (place OR time)<br>"Where / when":<br><em>La ville <strong>où</strong> j'habite. / Le jour <strong>où</strong> je suis arrivé.</em></div>
            </div>
            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Watch Out for Elision!</div>
                <div class="callout-content">
                    <p><strong>QUE → QU'</strong> before a vowel (<em>qu'il</em>), whereas <strong>QUI NEVER elides</strong> (<em>qui habite</em>)!</p>
                </div>
            </div>
            {l4_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Les pronoms relatifs simples : QUI, QUE, OÙ</h2>
            <div class="conjugation-grid">
                <div><strong>QUI</strong> = sujet (+ verbe)<br><em>L'ami <strong>qui</strong> habite à Liège.</em></div>
                <div><strong>QUE / QU'</strong> = COD (+ sujet + verbe)<br><em>Le livre <strong>qu'</strong>il lit.</em></div>
                <div><strong>OÙ</strong> = lieu ou temps<br><em>La ville <strong>où</strong> je vis. Le jour <strong>où</strong> il est venu.</em></div>
            </div>
            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Élision</div>
                <div class="callout-content">
                    <p><strong>QUE</strong> devient <strong>QU'</strong> devant une voyelle, mais <strong>QUI</strong> ne s'élide jamais !</p>
                </div>
            </div>
            {l4_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Заполните пропуск: « C'est un restaurant ___ propose de très bonnes frites. »",
                    "text_uk": "Заповніть пропуск: « C'est un restaurant ___ propose de très bonnes frites. »",
                    "text_en": "Fill in the blank: 'C'est un restaurant ___ propose de très bonnes frites.'",
                    "text_fr": "Complétez : « C'est un restaurant ___ propose de très bonnes frites. »",
                    "choices": [
                        ("qui", "qui", "qui", "qui", True),
                        ("que", "que", "que", "que", False),
                        ("où", "où", "où", "où", False),
                        ("qu'", "qu'", "qu'", "qu'", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « Voici le livre ___ j'ai acheté hier. »",
                    "text_uk": "Заповніть пропуск: « Voici le livre ___ j'ai acheté hier. »",
                    "text_en": "Fill in the blank: 'Voici le livre ___ j'ai acheté hier.'",
                    "text_fr": "Complétez : « Voici le livre ___ j'ai acheté hier. »",
                    "choices": [
                        ("que", "que", "que", "que", True),
                        ("qui", "qui", "qui", "qui", False),
                        ("où", "où", "où", "où", False),
                        ("quoi", "quoi", "quoi", "quoi", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « Je me souviens du jour ___ nous sommes arrivés en Belgique. »",
                    "text_uk": "Заповніть пропуск: « Je me souviens du jour ___ nous sommes arrivés en Belgique. »",
                    "text_en": "Fill in the blank: 'Je me souviens du jour ___ nous sommes arrivés en Belgique.'",
                    "text_fr": "Complétez : « Je me souviens du jour ___ nous sommes arrivés en Belgique. »",
                    "choices": [
                        ("où", "où", "où", "où", True),
                        ("qui", "qui", "qui", "qui", False),
                        ("que", "que", "que", "que", False),
                        ("quand", "quand", "quand", "quand", False),
                    ],
                },
                {
                    "text_ru": "Выберите грамматически правильную фразу (элизия!):",
                    "text_uk": "Оберіть граматично правильне речення (елізія!):",
                    "text_en": "Choose the grammatically correct sentence (elision!):",
                    "text_fr": "Quelle phrase est correcte ?",
                    "choices": [
                        ("L'homme qui habite ici est médecin.", "L'homme qui habite ici est médecin.", "L'homme qui habite ici est médecin.", "L'homme qui habite ici est médecin.", True),
                        ("L'homme qu'habite ici est médecin.", "L'homme qu'habite ici est médecin.", "L'homme qu'habite ici est médecin.", "L'homme qu'habite ici est médecin.", False),
                        ("L'homme que habite ici est médecin.", "L'homme que habite ici est médecin.", "L'homme que habite ici est médecin.", "L'homme que habite ici est médecin.", False),
                        ("L'homme où habite ici est médecin.", "L'homme où habite ici est médecin.", "L'homme où habite ici est médecin.", "L'homme où habite ici est médecin.", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 5: TIME MARKERS (DEPUIS, PENDANT, IL Y A, DANS, POUR)
        # =====================================================================
        {
            "topic": t_grammar,
            "order": 47,
            "data_lesson_id": "lesson-time-markers",
            "title_uk": "⏳ Прийменники часу (Depuis, Pendant, Il y a, Dans, Pour)",
            "title_ru": "⏳ Предлоги и маркеры времени (Depuis, Pendant, Il y a, Dans, Pour)",
            "title_en": "⏳ Time Prepositions (Depuis, Pendant, Il y a, Dans, Pour)",
            "title_fr": "⏳ Les marqueurs de temps (Depuis, Pendant, Il y a, Dans, Pour)",
            "content_html_ru": f"""
            <h2>Предлоги времени A2 — больше никакой путаницы!</h2>
            <p>Эти 5 маркеров — один из главных критериев уровня <strong>A2</strong>. Каждый отвечает на свой вопрос и дружит со своим временем глагола.</p>

            <h3>1. 📊 Шпаргалка по 5 маркерам</h3>
            <div class="conjugation-grid">
                <div><strong>DEPUIS</strong> (с / уже ... — и всё ещё!)<br><strong>Время: Présent!</strong><br><em>J'habite ici <strong>depuis 2 ans</strong> / <strong>depuis 2024</strong>.</em></div>
                <div><strong>PENDANT</strong> (в течение — ограниченный срок)<br><strong>Время: чаще Passé Composé</strong><br><em>J'ai étudié <strong>pendant 3 heures</strong>.</em></div>
                <div><strong>IL Y A</strong> (... назад)<br><strong>Время: Passé Composé!</strong><br><em>Je suis arrivé <strong>il y a 3 jours</strong>.</em></div>
                <div><strong>DANS</strong> (через ...)<br><strong>Время: Présent / Futur!</strong><br><em>Le train part <strong>dans 10 minutes</strong>.</em></div>
                <div><strong>POUR</strong> (на какой срок — план)<br><strong>Время: Présent / Futur</strong><br><em>Je pars à Gand <strong>pour le week-end</strong>.</em></div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Главная ошибка: DEPUIS vs PENDANT</div>
                <div class="callout-content">
                    <p>Если действие <strong>началось в прошлом и продолжается прямо сейчас</strong> — это <strong>DEPUIS + Présent</strong> (<em>J'apprends le français depuis 6 mois</em>).<br>
                    Если период <strong>уже закрыт</strong> (имеет начало и конец) — это <strong>PENDANT</strong> (<em>J'ai habité à Paris pendant 2 ans</em>).</p>
                </div>
            </div>
            {l5_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Прийменники часу A2 — без жодної плутанини!</h2>
            <div class="conjugation-grid">
                <div><strong>DEPUIS</strong> (з / вже ... — і досі!)<br><strong>Час: Présent!</strong><br><em>J'habite ici <strong>depuis 2 ans</strong>.</em></div>
                <div><strong>PENDANT</strong> (протягом — обмежений термін)<br><strong>Час: часто Passé Composé</strong><br><em>J'ai étudié <strong>pendant 3 heures</strong>.</em></div>
                <div><strong>IL Y A</strong> (... тому)<br><strong>Час: Passé Composé!</strong><br><em>Je suis arrivé <strong>il y a 3 jours</strong>.</em></div>
                <div><strong>DANS</strong> (через ...)<br><strong>Час: Présent / Futur!</strong><br><em>Le train part <strong>dans 10 minutes</strong>.</em></div>
                <div><strong>POUR</strong> (на який термін — план)<br><em>Je pars <strong>pour une semaine</strong>.</em></div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ DEPUIS vs PENDANT</div>
                <div class="callout-content">
                    <p>Дія <strong>триває досі</strong> → <strong>DEPUIS + Présent</strong>.<br>
                    Період <strong>завершений</strong> → <strong>PENDANT</strong>.</p>
                </div>
            </div>
            {l5_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Time Prepositions (A2): Depuis, Pendant, Il y a, Dans, Pour</h2>
            <div class="conjugation-grid">
                <div><strong>DEPUIS</strong> (since / for — still ongoing!)<br><strong>Tense: Present</strong><br><em>J'habite ici <strong>depuis 2 ans</strong>.</em></div>
                <div><strong>PENDANT</strong> (for / during — bounded period)<br><strong>Tense: often Passé Composé</strong><br><em>J'ai étudié <strong>pendant 3 heures</strong>.</em></div>
                <div><strong>IL Y A</strong> (... ago)<br><strong>Tense: Passé Composé</strong><br><em>Je suis arrivé <strong>il y a 3 jours</strong>.</em></div>
                <div><strong>DANS</strong> (in ... from now)<br><strong>Tense: Present / Future</strong><br><em>Le train part <strong>dans 10 minutes</strong>.</em></div>
                <div><strong>POUR</strong> (for — planned future duration)<br><em>Je pars <strong>pour une semaine</strong>.</em></div>
            </div>
            {l5_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Les marqueurs de temps : Depuis, Pendant, Il y a, Dans, Pour</h2>
            <div class="conjugation-grid">
                <div><strong>DEPUIS</strong> (+ Présent) : action qui continue (<em>depuis 2 ans</em>)</div>
                <div><strong>PENDANT</strong> : durée limitée (<em>pendant 3 heures</em>)</div>
                <div><strong>IL Y A</strong> (+ Passé Composé) : moment passé (<em>il y a 3 jours</em>)</div>
                <div><strong>DANS</strong> (+ Présent/Futur) : moment futur (<em>dans 10 minutes</em>)</div>
                <div><strong>POUR</strong> : durée prévue (<em>pour une semaine</em>)</div>
            </div>
            {l5_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Заполните пропуск (действие продолжается сейчас): « J'étudie le français ___ six mois. »",
                    "text_uk": "Заповніть пропуск (дія триває досі): « J'étudie le français ___ six mois. »",
                    "text_en": "Fill in the blank (still ongoing): 'J'étudie le français ___ six mois.'",
                    "text_fr": "Complétez : « J'étudie le français ___ six mois. »",
                    "choices": [
                        ("depuis", "depuis", "depuis", "depuis", True),
                        ("il y a", "il y a", "il y a", "il y a", False),
                        ("dans", "dans", "dans", "dans", False),
                        ("pour", "pour", "pour", "pour", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « Je suis arrivé à Bruxelles ___ deux semaines. » (2 недели назад)",
                    "text_uk": "Заповніть пропуск: « Je suis arrivé à Bruxelles ___ deux semaines. » (2 тижні тому)",
                    "text_en": "Fill in the blank: 'Je suis arrivé à Bruxelles ___ deux semaines.' (2 weeks ago)",
                    "text_fr": "Complétez : « Je suis arrivé à Bruxelles ___ deux semaines. »",
                    "choices": [
                        ("il y a", "il y a", "il y a", "il y a", True),
                        ("dans", "dans", "dans", "dans", False),
                        ("depuis", "depuis", "depuis", "depuis", False),
                        ("pour", "pour", "pour", "pour", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « Le bus arrive ___ cinq minutes. » (через 5 минут)",
                    "text_uk": "Заповніть пропуск: « Le bus arrive ___ cinq minutes. » (через 5 хвилин)",
                    "text_en": "Fill in the blank: 'Le bus arrive ___ cinq minutes.' (in 5 minutes)",
                    "text_fr": "Complétez : « Le bus arrive ___ cinq minutes. »",
                    "choices": [
                        ("dans", "dans", "dans", "dans", True),
                        ("il y a", "il y a", "il y a", "il y a", False),
                        ("depuis", "depuis", "depuis", "depuis", False),
                        ("pendant", "pendant", "pendant", "pendant", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск (завершённый период в прошлом): « J'ai travaillé en France ___ trois ans. »",
                    "text_uk": "Заповніть пропуск (завершений період у минулому): « J'ai travaillé en France ___ trois ans. »",
                    "text_en": "Fill in the blank (completed past duration): 'J'ai travaillé en France ___ trois ans.'",
                    "text_fr": "Complétez : « J'ai travaillé en France ___ trois ans. »",
                    "choices": [
                        ("pendant", "pendant", "pendant", "pendant", True),
                        ("dans", "dans", "dans", "dans", False),
                        ("depuis", "depuis", "depuis", "depuis", False),
                        ("il y a", "il y a", "il y a", "il y a", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 6: SAVOIR VS CONNAÎTRE & KEY 3RD-GROUP VERBS
        # =====================================================================
        {
            "topic": t_verbs,
            "order": 48,
            "data_lesson_id": "lesson-savoir-connaitre-3rd-group",
            "title_uk": "🧠 Savoir vs Connaître та головні дієслова 3-ї групи",
            "title_ru": "🧠 Savoir vs Connaître и важные глаголы 3-й группы",
            "title_en": "🧠 Savoir vs. Connaître & Key 3rd-Group Verbs",
            "title_fr": "🧠 Savoir ou Connaître et verbes clés du 3e groupe",
            "content_html_ru": f"""
            <h2>Savoir vs Connaître («знать») и топ глаголов 3-й группы</h2>
            <p>Во французском языке глагол «знать» делится на два: <strong>savoir</strong> и <strong>connaître</strong>. Различать их — обязательный навык уровня A2.</p>

            <h3>1. 🧠 SAVOIR vs CONNAÎTRE</h3>
            <div class="conjugation-grid">
                <div><strong>SAVOIR</strong> (уметь / знать факт)<br>
                    <em>je sais, tu sais, il sait, nous savons, vous savez, ils savent</em><br>
                    • + <strong>инфинитив</strong>: <em>Je sais nager / conduire.</em><br>
                    • + <strong>придаточное (que / où / quand)</strong>: <em>Je sais où il habite.</em>
                </div>
                <div><strong>CONNAÎTRE</strong> (быть знакомым с...)<br>
                    <em>je connais, tu connais, il connaît, nous connaissons, vous connaissez, ils connaissent</em><br>
                    • + <strong>ТОЛЬКО существительное</strong> (человек, город, фильм, песня):<br>
                    <em>Je connais Bruxelles. / Tu connais Paul ?</em>
                </div>
            </div>

            <h3>2. ⚡ 6 незаменимых глаголов 3-й группы (Présent + Participe Passé)</h3>
            <div class="conjugation-grid">
                <div><strong>DIRE (сказать)</strong> — <em>dit</em><br>je dis, nous disons, <strong>vous dites</strong> ⚠️, ils disent</div>
                <div><strong>LIRE (читать)</strong> — <em>lu</em><br>je lis, nous lisons, vous lisez, ils lisent</div>
                <div><strong>ÉCRIRE (писать)</strong> — <em>écrit</em><br>j'écris, nous écrivons, vous écrivez, ils écrivent</div>
                <div><strong>VOIR (видеть)</strong> — <em>vu</em><br>je vois, nous voyons, vous voyez, ils voient</div>
                <div><strong>BOIRE (пить)</strong> — <em>bu</em><br>je bois, nous buvons, vous buvez, ils boivent</div>
                <div><strong>PARTIR / SORTIR / DORMIR</strong><br>je pars / sors / dors — nous partons / sortons / dormons</div>
            </div>
            {l6_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Savoir vs Connaître («знати») та головні дієслова 3-ї групи</h2>
            <h3>1. 🧠 SAVOIR vs CONNAÎTRE</h3>
            <div class="conjugation-grid">
                <div><strong>SAVOIR</strong> (вміти / знати факт)<br>
                    <em>je sais, tu sais, il sait, nous savons, vous savez, ils savent</em><br>
                    • + <strong>інфінітив</strong>: <em>Je sais nager.</em><br>
                    • + <strong>que / où / quand</strong>: <em>Je sais où il habite.</em>
                </div>
                <div><strong>CONNAÎTRE</strong> (бути знайомим із...)<br>
                    <em>je connais, nous connaissons, ils connaissent</em><br>
                    • + <strong>ЛИШЕ іменник</strong> (людина, місто, фільм):<br>
                    <em>Je connais Bruxelles. / Tu connais Paul ?</em>
                </div>
            </div>

            <h3>2. ⚡ 6 незамінних дієслів 3-ї групи</h3>
            <div class="conjugation-grid">
                <div><strong>DIRE</strong> (<em>dit</em>): je dis, nous disons, <strong>vous dites</strong> ⚠️</div>
                <div><strong>LIRE</strong> (<em>lu</em>): je lis, nous lisons, ils lisent</div>
                <div><strong>ÉCRIRE</strong> (<em>écrit</em>): j'écris, nous écrivons, ils écrivent</div>
                <div><strong>VOIR</strong> (<em>vu</em>): je vois, nous voyons, ils voient</div>
                <div><strong>BOIRE</strong> (<em>bu</em>): je bois, nous buvons, ils boivent</div>
                <div><strong>PARTIR / SORTIR / DORMIR</strong>: je pars / sors / dors</div>
            </div>
            {l6_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Savoir vs. Connaître & Essential 3rd-Group Verbs</h2>
            <h3>1. 🧠 SAVOIR vs. CONNAÎTRE ("to know")</h3>
            <div class="conjugation-grid">
                <div><strong>SAVOIR</strong> (skill / fact)<br>
                    <em>sais, sais, sait, savons, savez, savent</em><br>
                    • + <strong>infinitive</strong>: <em>Je sais nager.</em><br>
                    • + <strong>clause (que / où / si)</strong>: <em>Je sais où il habite.</em>
                </div>
                <div><strong>CONNAÎTRE</strong> (be familiar with)<br>
                    <em>connais, connaît, connaissons, connaissez, connaissent</em><br>
                    • + <strong>NOUN ONLY</strong> (person, place, book):<br>
                    <em>Je connais Bruxelles. / Tu connais Paul ?</em>
                </div>
            </div>

            <h3>2. ⚡ 6 Essential 3rd-Group Irregular Verbs</h3>
            <div class="conjugation-grid">
                <div><strong>DIRE</strong> (<em>dit</em>): je dis, nous disons, <strong>vous dites</strong> ⚠️</div>
                <div><strong>LIRE</strong> (<em>lu</em>): je lis, nous lisons, ils lisent</div>
                <div><strong>ÉCRIRE</strong> (<em>écrit</em>): j'écris, nous écrivons, ils écrivent</div>
                <div><strong>VOIR</strong> (<em>vu</em>): je vois, nous voyons, ils voient</div>
                <div><strong>BOIRE</strong> (<em>bu</em>): je bois, nous buvons, ils boivent</div>
                <div><strong>PARTIR / SORTIR / DORMIR</strong>: je pars / sors / dors</div>
            </div>
            {l6_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Savoir ou Connaître et verbes essentiels du 3e groupe</h2>
            <div class="conjugation-grid">
                <div><strong>SAVOIR</strong> + infinitif / phrase (<em>Je sais nager, je sais qu'il vient</em>)</div>
                <div><strong>CONNAÎTRE</strong> + nom (<em>Je connais Bruxelles, je connais Paul</em>)</div>
            </div>
            <div class="conjugation-grid">
                <div><strong>DIRE :</strong> je dis, nous disons, <strong>vous dites</strong> ⚠️</div>
                <div><strong>LIRE / ÉCRIRE :</strong> nous lisons / nous écrivons</div>
                <div><strong>BOIRE :</strong> je bois, nous buvons, ils boivent</div>
                <div><strong>PARTIR / SORTIR / DORMIR :</strong> je pars, je sors, je dors</div>
            </div>
            {l6_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильный глагол: « Tu ___ jouer de la guitare ? » (умеешь играть на гитаре)",
                    "text_uk": "Оберіть правильне дієслово: « Tu ___ jouer de la guitare ? »",
                    "text_en": "Choose the right verb: 'Tu ___ jouer de la guitare ?'",
                    "text_fr": "Complétez : « Tu ___ jouer de la guitare ? »",
                    "choices": [
                        ("sais", "sais", "sais", "sais", True),
                        ("connais", "connais", "connais", "connais", False),
                        ("sait", "sait", "sait", "sait", False),
                        ("connaît", "connaît", "connaît", "connaît", False),
                    ],
                },
                {
                    "text_ru": "Выберите правильный глагол: « Je ___ très bien ce quartier de Bruxelles. »",
                    "text_uk": "Оберіть правильне дієслово: « Je ___ très bien ce quartier de Bruxelles. »",
                    "text_en": "Choose the right verb: 'Je ___ très bien ce quartier de Bruxelles.'",
                    "text_fr": "Complétez : « Je ___ très bien ce quartier de Bruxelles. »",
                    "choices": [
                        ("connais", "connais", "connais", "connais", True),
                        ("sais", "sais", "sais", "sais", False),
                        ("savons", "savons", "savons", "savons", False),
                        ("connaît", "connaît", "connaît", "connaît", False),
                    ],
                },
                {
                    "text_ru": "Какая форма глагола « dire » для местоимения « vous »?",
                    "text_uk": "Яка форма дієслова « dire » для займенника « vous »?",
                    "text_en": "What is the 'vous' present form of 'dire'?",
                    "text_fr": "Quelle est la forme correcte de « dire » avec « vous » ?",
                    "choices": [
                        ("vous dites", "vous dites", "vous dites", "vous dites", True),
                        ("vous disez", "vous disez", "vous disez", "vous disez", False),
                        ("vous direz", "vous direz", "vous direz", "vous direz", False),
                        ("vous disons", "vous disons", "vous disons", "vous disons", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск (boire): « Le matin, ils ___ du café. »",
                    "text_uk": "Заповніть пропуск (boire): « Le matin, ils ___ du café. »",
                    "text_en": "Fill in the blank (boire): 'Le matin, ils ___ du café.'",
                    "text_fr": "Complétez avec « boire » : « Le matin, ils ___ du café. »",
                    "choices": [
                        ("boivent", "boivent", "boivent", "boivent", True),
                        ("buvent", "buvent", "buvent", "buvent", False),
                        ("boisent", "boisent", "boisent", "boisent", False),
                        ("boient", "boient", "boient", "boient", False),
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
    seed_a2_grammar_pack()
    print("A2 Grammar Pack (6 lessons) seeded successfully!")
