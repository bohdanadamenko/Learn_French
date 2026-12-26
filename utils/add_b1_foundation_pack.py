"""
Script to create Topic 9 (CEFR B1 Foundation) with 6 comprehensive multilingual lessons,
interactive 3D flip-cards, and quizzes in UK, RU, EN, and FR:
  1. lesson-b1-subjonctif           - Le Subjonctif Présent
  2. lesson-b1-plus-que-parfait     - Le Plus-que-parfait
  3. lesson-b1-conditionnel-passe   - Le Conditionnel Passé & Hypothèses avec Si
  4. lesson-b1-relatifs-dont-lequel - Dont, Lequel, Ce qui / Ce que
  5. lesson-b1-voix-passive         - La Voix Passive
  6. lesson-b1-pro-belgium          - Français professionnel & entretien d'embauche en Belgique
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


def seed_b1_module():
    topic_b1, created = Topic.objects.update_or_create(
        order=9,
        defaults={
            "title": "Рівень B1: Впевнена французька",
            "title_uk": "Рівень B1: Впевнена французька",
            "title_ru": "Уровень B1: Уверенный французский",
            "title_en": "Level B1: Intermediate French",
            "title_fr": "Niveau B1 : Français intermédiaire",
            "emoji": "🎯",
        },
    )
    print(f"Topic {'created' if created else 'updated'}: {topic_b1.emoji} {topic_b1.title_ru}")

    # Cards helper per lesson
    c1_ru = make_flip_cards([
        ("Нужно, чтобы ты пришёл", "Il faut que tu viennes", "il faut que + Subjonctif"),
        ("Я хочу, чтобы он знал", "Je veux qu'il sache", "savoir ➔ sache (исключение!)"),
        ("Я рад, что ты здесь", "Je suis content que tu sois là", "être ➔ sois, soit, soyons, soyez"),
        ("Хотя идёт дождь", "Bien qu'il pleuve", "bien que + Subjonctif"),
        ("Чтобы мы могли работать", "Pour que nous puissions travailler", "pouvoir ➔ puisse / puissions"),
        ("Нужно, чтобы я сделал это", "Il faut que je fasse ça", "faire ➔ fasse"),
    ], "Карточки: Le Subjonctif", "Нажмите для проверки:", "Нажмите для перевода")
    c1_uk = make_flip_cards([
        ("Потрібно, щоб ти прийшов", "Il faut que tu viennes", "il faut que + Subjonctif"),
        ("Я хочу, щоб він знав", "Je veux qu'il sache", "savoir ➔ sache"),
        ("Я радий, що ти тут", "Je suis content que tu sois là", "être ➔ sois"),
        ("Хоча йде дощ", "Bien qu'il pleuve", "bien que + Subjonctif"),
        ("Щоб ми могли працювати", "Pour que nous puissions travailler", "pouvoir ➔ puissions"),
        ("Потрібно, щоб я зробив це", "Il faut que je fasse ça", "faire ➔ fasse"),
    ], "Картки: Le Subjonctif", "Натисніть для перевірки:", "Натисніть для перекладу")
    c1_en = make_flip_cards([
        ("You have to come", "Il faut que tu viennes", "il faut que + Subjunctive"),
        ("I want him to know", "Je veux qu'il sache", "savoir ➔ sache (irregular)"),
        ("I'm glad you're here", "Je suis content que tu sois là", "être ➔ sois"),
        ("Although it's raining", "Bien qu'il pleuve", "bien que + Subjunctive"),
        ("So that we can work", "Pour que nous puissions travailler", "pouvoir ➔ puissions"),
        ("I must do this", "Il faut que je fasse ça", "faire ➔ fasse"),
    ], "Flashcards: Subjonctif Présent", "Click to flip:", "Click to flip")
    c1_fr = make_flip_cards([
        ("⚖️ Obligation", "Il faut que tu viennes", "Il faut que + subjonctif"),
        ("🧠 Irrégulier SAVOIR", "Je veux qu'il sache", "sache, sachions, sachent"),
        ("😊 Émotion + ÊTRE", "Je suis content que tu sois là", "sois, soit, soyons, soyez"),
        ("🌧️ Concession", "Bien qu'il pleuve", "Bien que + subjonctif"),
        ("🎯 But + POUVOIR", "Pour que nous puissions réussir", "puisse, puissions"),
        ("⚡ Irrégulier FAIRE", "Il faut que je fasse un effort", "fasse, fassions"),
    ], "Cartes mémoire : Le Subjonctif", "Cliquez pour retourner :", "Cliquer pour retourner")

    c2_ru = make_flip_cards([
        ("Я уже поел, когда он пришёл", "J'avais déjà mangé quand il est arrivé", "avais + mangé (до прихода!)"),
        ("Она ушла до моего звонка", "Elle était partie avant mon appel", "être в Imparfait + согласование -e"),
        ("Мы купили билеты заранее", "Nous avions acheté les billets à l'avance", "avions + acheté"),
        ("Они забыли ключи дома", "Ils avaient oublié leurs clés", "avaient + oublié"),
        ("Я никогда не видел этот город раньше", "Je n'avais jamais vu cette ville", "jamais между avaient и vu"),
        ("Поезд уже ушёл", "Le train était déjà parti", "partir ➔ être (était parti)"),
    ], "Карточки: Le Plus-que-parfait", "Нажмите для проверки:", "Нажмите для перевода")
    c2_uk = make_flip_cards([
        ("Я вже поїв, коли він прийшов", "J'avais déjà mangé quand il est arrivé", "avais + mangé"),
        ("Вона пішла до мого дзвінка", "Elle était partie avant mon appel", "était + partie"),
        ("Ми купили квитки заздалегідь", "Nous avions acheté les billets", "avions + acheté"),
        ("Вони забули ключі", "Ils avaient oublié leurs clés", "avaient + oublié"),
        ("Я ніколи не бачив це місто раніше", "Je n'avais jamais vu cette ville", "n'avais jamais vu"),
        ("Поїзд вже вирушив", "Le train était déjà parti", "était déjà parti"),
    ], "Картки: Le Plus-que-parfait", "Натисніть для перевірки:", "Натисніть для перекладу")
    c2_en = make_flip_cards([
        ("I had already eaten", "J'avais déjà mangé", "Imparfait of avoir + past participle"),
        ("She had left before I called", "Elle était partie avant mon appel", "Imparfait of être + agreement"),
        ("We had bought the tickets", "Nous avions acheté les billets", "avions + acheté"),
        ("They had forgotten the keys", "Ils avaient oublié leurs clés", "avaient + oublié"),
        ("I had never seen this city", "Je n'avais jamais vu cette ville", "jamais before participle"),
        ("The train had already left", "Le train était déjà parti", "partir uses être"),
    ], "Flashcards: Plus-que-parfait", "Click to flip:", "Click to flip")
    c2_fr = make_flip_cards([
        ("⏪ Action antérieure à une autre au passé", "J'avais déjà mangé quand il est arrivé", "Imparfait d'avoir/être + participe passé"),
        ("🚶 Avec ÊTRE (accord !)", "Elle était partie", "Accord féminin : partie"),
        ("🎟️ Avant le voyage", "Nous avions réservé l'hôtel", "avions + réservé"),
        ("🔑 Oubli antérieur", "Ils avaient oublié leurs clés", "avaient + oublié"),
        ("🚫 Négation complexe", "Je n'avais jamais vu Bruges", "jamais avant le participe"),
        ("🚆 Transport", "Le train était déjà parti", "était + parti"),
    ], "Cartes mémoire : Le Plus-que-parfait", "Cliquez pour retourner :", "Cliquer pour retourner")

    c3_ru = make_flip_cards([
        ("Если бы у меня было время, я бы поехал", "Si j'avais le temps, je voyagerais", "Si + Imparfait ➔ Conditionnel Présent"),
        ("На твоём месте я бы принял предложение", "À ta place, j'accepterais l'offre", "Вежливый совет B1"),
        ("Мне следовало бы позвонить (сожаление)", "J'aurais dû appeler", "Conditionnel Passé от devoir"),
        ("Я бы хотел пойти туда вчера", "J'aurais aimé y aller hier", "Conditionnel Passé от aimer"),
        ("Если бы я знал, я бы пришёл!", "Si j'avais su, je serais venu !", "Si + Plus-que-parfait ➔ Cond. Passé"),
        ("Ты мог бы меня предупредить", "Tu aurais pu me prévenir", "Conditionnel Passé от pouvoir"),
    ], "Карточки: Conditionnel Passé & Si", "Нажмите для проверки:", "Нажмите для перевода")
    c3_uk = make_flip_cards([
        ("Якби я мав час, я б подорожував", "Si j'avais le temps, je voyagerais", "Si + Imparfait ➔ Cond. Présent"),
        ("На твоєму місці я б погодився", "À ta place, j'accepterais", "Порада B1"),
        ("Мені варто було зателефонувати", "J'aurais dû appeler", "Жаль про минуле"),
        ("Я б хотів піти туди вчора", "J'aurais aimé y aller hier", "aurais + aimé"),
        ("Якби я знав, я б прийшов!", "Si j'avais su, je serais venu !", "Si + PQP ➔ Cond. Passé"),
        ("Ти міг би мене попередити", "Tu aurais pu me prévenir", "aurais + pu"),
    ], "Картки: Conditionnel Passé та Si", "Натисніть для перевірки:", "Натисніть для перекладу")
    c3_en = make_flip_cards([
        ("If I had time, I would travel", "Si j'avais le temps, je voyagerais", "Si + Imparfait ➔ Cond. Présent"),
        ("In your place, I would accept", "À ta place, j'accepterais", "Advice"),
        ("I should have called", "J'aurais dû appeler", "Regret (devoir)"),
        ("I would have liked to go", "J'aurais aimé y aller", "Unfulfilled wish"),
        ("If I had known, I would have come!", "Si j'avais su, je serais venu !", "Si + PQP ➔ Cond. Passé"),
        ("You could have warned me", "Tu aurais pu me prévenir", "Reproach (pouvoir)"),
    ], "Flashcards: Conditionnel Passé & Hypotheses", "Click to flip:", "Click to flip")
    c3_fr = make_flip_cards([
        ("💭 Hypothèse sur le présent", "Si j'avais le temps, je voyagerais", "Si + Imparfait ➔ Conditionnel présent"),
        ("😔 Regret (devoir)", "J'aurais dû appeler", "Conditionnel passé : aurais + dû"),
        ("💔 Souhait non réalisé", "J'aurais aimé venir", "aurais + aimé"),
        ("⏪ Hypothèse sur le passé", "Si j'avais su, je serais venu", "Si + Plus-que-parfait ➔ Cond. passé"),
        ("🗣️ Reproche (pouvoir)", "Tu aurais pu me prévenir", "aurais + pu"),
        ("💡 Conseil", "À ta place, j'accepterais", "Conditionnel présent"),
    ], "Cartes mémoire : Hypothèses et regrets", "Cliquez pour retourner :", "Cliquer pour retourner")

    c4_ru = make_flip_cards([
        ("Фильм, о котором я говорю (parler DE)", "Le film dont je parle", "DONT заменяет DE + сущ.!"),
        ("Книга, которая мне нужна (avoir besoin DE)", "Le livre dont j'ai besoin", "avoir besoin DE ➔ dont"),
        ("То, что меня интересует (подлежащее)", "Ce qui m'intéresse", "CE QUI + глагол"),
        ("То, что я хочу сказать (дополнение)", "Ce que je veux dire", "CE QUE + подлежащее + глагол"),
        ("Причина, по которой я здесь", "La raison pour laquelle je suis ici", "lequel / laquelle согласуется!"),
        ("То, о чём я мечтаю (rêver DE)", "Ce dont je rêve", "CE DONT + глагол с предлогом DE"),
    ], "Карточки: Dont, Lequel, Ce qui/que", "Нажмите для проверки:", "Нажмите для перевода")
    c4_uk = make_flip_cards([
        ("Фільм, про який я говорю", "Le film dont je parle", "parler DE ➔ dont"),
        ("Книга, яка мені потрібна", "Le livre dont j'ai besoin", "avoir besoin DE ➔ dont"),
        ("Те, що мене цікавить", "Ce qui m'intéresse", "CE QUI + дієслово"),
        ("Те, що я хочу сказати", "Ce que je veux dire", "CE QUE + підмет + дієслово"),
        ("Причина, через яку я тут", "La raison pour laquelle je suis ici", "pour laquelle (жін. р.)"),
        ("Те, про що я мрію", "Ce dont je rêve", "rêver DE ➔ ce dont"),
    ], "Картки: Dont, Lequel, Ce qui/que", "Натисніть для перевірки:", "Натисніть для перекладу")
    c4_en = make_flip_cards([
        ("The movie I'm talking about", "Le film dont je parle", "DONT replaces DE + noun"),
        ("The book I need", "Le livre dont j'ai besoin", "avoir besoin DE ➔ dont"),
        ("What interests me (subject)", "Ce qui m'intéresse", "CE QUI + verb"),
        ("What I want to say (object)", "Ce que je veux dire", "CE QUE + subject + verb"),
        ("The reason why I'm here", "La raison pour laquelle je suis ici", "laquelle agrees with raison"),
        ("What I dream of", "Ce dont je rêve", "rêver DE ➔ ce dont"),
    ], "Flashcards: Dont, Lequel, Ce qui/que", "Click to flip:", "Click to flip")
    c4_fr = make_flip_cards([
        ("🔗 Remplace DE + nom", "Le film dont je parle", "parler de, avoir besoin de, être fier de"),
        ("📌 Ce + sujet", "Ce qui m'intéresse, c'est...", "CE QUI + verbe"),
        ("📌 Ce + COD", "Ce que je préfère, c'est...", "CE QUE + sujet + verbe"),
        ("📌 Ce + DE", "Ce dont j'ai besoin, c'est...", "CE DONT + verbe avec DE"),
        ("🎯 Préposition + chose", "La raison pour laquelle...", "lequel / laquelle / lesquels / lesquelles"),
        ("🪑 Sur lequel", "La chaise sur laquelle je suis assis", "Accord féminin singulier"),
    ], "Cartes mémoire : Pronoms relatifs B1", "Cliquez pour retourner :", "Cliquer pour retourner")

    c5_ru = make_flip_cards([
        ("Письмо отправлено (наст.)", "La lettre est envoyée", "être + согласованное причастие (-ée)"),
        ("Музей был открыт в 1990 г.", "Le musée a été ouvert en 1990", "Passé Composé от être: a été"),
        ("Решение будет принято завтра", "La décision sera prise demain", "Futur от être: sera + prise"),
        ("Книга написана этим автором", "Le livre est écrit par cet auteur", "Исполнитель вводится через PAR"),
        ("Он любим всеми (чувства ➔ DE)", "Il est aimé de tous", "С глаголами чувств часто DE"),
        ("В Бельгии говорят на 3 языках (живой аналог)", "En Belgique, on parle trois langues", "В устной речи вместо пассива часто ON!"),
    ], "Карточки: La Voix Passive", "Нажмите для проверки:", "Нажмите для перевода")
    c5_uk = make_flip_cards([
        ("Лист надіслано", "La lettre est envoyée", "est + envoyée (узгодження!)"),
        ("Музей був відкритий у 1990 р.", "Le musée a été ouvert en 1990", "a été + ouvert"),
        ("Рішення буде прийнято завтра", "La décision sera prise demain", "sera + prise"),
        ("Книга написана цим автором", "Le livre est écrit par cet auteur", "Виконавець через PAR"),
        ("Його люблять усі", "Il est aimé de tous", "З почуттями часто DE"),
        ("У Бельгії розмовляють 3 мовами", "En Belgique, on parle trois langues", "У розмовній мові частіше ON"),
    ], "Картки: La Voix Passive", "Натисніть для перевірки:", "Натисніть для перекладу")
    c5_en = make_flip_cards([
        ("The letter is sent", "La lettre est envoyée", "être + past participle (agrees!)"),
        ("The museum was opened in 1990", "Le musée a été ouvert en 1990", "Passé Composé passive: a été"),
        ("The decision will be made tomorrow", "La décision sera prise demain", "Future passive: sera + prise"),
        ("Written by this author", "Écrit par cet auteur", "Agent introduced by PAR"),
        ("Loved by everyone", "Aimé de tous", "DE with verbs of feeling"),
        ("Three languages are spoken (natural)", "On parle trois langues", "French prefers ON in speech"),
    ], "Flashcards: Passive Voice", "Click to flip:", "Click to flip")
    c5_fr = make_flip_cards([
        ("🔄 Présent passif", "La lettre est envoyée", "Accord obligatoire avec le sujet !"),
        ("🕰️ Passé composé passif", "Le musée a été ouvert en 1990", "a été + participe passé"),
        ("🔮 Futur passif", "La décision sera prise demain", "sera + participe passé"),
        ("👤 Complément d'agent", "Écrit par cet auteur", "Généralement introduit par PAR"),
        ("❤️ Verbes de sentiment", "Il est respecté de tous", "Souvent introduit par DE"),
        ("🗣️ Alternative naturelle", "On parle trois langues en Belgique", "Très fréquent à l'oral"),
    ], "Cartes mémoire : La Voix Passive", "Cliquez pour retourner :", "Cliquer pour retourner")

    c6_ru = make_flip_cards([
        ("Собеседование при приёме на работу", "Un entretien d'embauche", "[антрётьен дамбош]"),
        ("Мотивационное письмо и резюме", "Une lettre de motivation et un CV", "Стандартный пакет в Бельгии"),
        ("Бессрочный / срочный контракт", "Un CDI / Un CDD", "Contrat à durée indéterminée / déterminée"),
        ("Удалённая работа", "Le télétravail", "Очень распространено в Брюсселе"),
        ("Талоны на питание (бельг. бонус 🇧🇪)", "Les chèques-repas", "Обычная часть соцпакета в Бельгии"),
        ("Мои сильные стороны", "Mes points forts / Mes compétences", "Ключевая фраза на собеседовании"),
    ], "Карточки: Собеседование в Бельгии", "Нажмите для проверки:", "Нажмите для перевода")
    c6_uk = make_flip_cards([
        ("Співбесіда при прийомі на роботу", "Un entretien d'embauche", "[антрьотьєн дамбош]"),
        ("Мотиваційний лист і резюме", "Une lettre de motivation et un CV", "Стандартний пакет у Бельгії"),
        ("Безстроковий / строковий контракт", "Un CDI / Un CDD", "CDI — найбажаніший контракт"),
        ("Дистанційна робота", "Le télétravail", "Дуже популярно в Брюсселі"),
        ("Талони на харчування 🇧🇪", "Les chèques-repas", "Частина соцпакета в Бельгії"),
        ("Мої сильні сторони", "Mes points forts / Mes compétences", "Ключова фраза на співбесіді"),
    ], "Картки: Співбесіда в Бельгії", "Натисніть для перевірки:", "Натисніть для перекладу")
    c6_en = make_flip_cards([
        ("Job interview", "Un entretien d'embauche", "Key career vocabulary"),
        ("Cover letter and CV", "Une lettre de motivation et un CV", "Standard application"),
        ("Permanent / Fixed-term contract", "Un CDI / Un CDD", "Employment contracts"),
        ("Remote work", "Le télétravail", "Very common in Brussels"),
        ("Meal vouchers (Belgian perk 🇧🇪)", "Les chèques-repas", "Standard Belgian benefit"),
        ("My strengths / skills", "Mes points forts / Mes compétences", "Interview staple"),
    ], "Flashcards: Job Interview in Belgium", "Click to flip:", "Click to flip")
    c6_fr = make_flip_cards([
        ("🤝 Rencontre avec le recruteur", "Un entretien d'embauche", "Préparer sa présentation en 2 min"),
        ("📄 Candidature", "Un CV et une lettre de motivation", "Postuler à une offre d'emploi"),
        ("📑 Types de contrats", "Un CDI / Un CDD", "Indéterminée / Déterminée"),
        ("🏠 Travailler de chez soi", "Le télétravail", "Souvent 2 à 3 jours par semaine"),
        ("🍽️ Avantage extra-légal 🇧🇪", "Les chèques-repas / écochèques", "Très courants en Belgique"),
        ("⭐ Se mettre en valeur", "Mes points forts et mes compétences", "Autonome, rigoureux, polyvalent"),
    ], "Cartes mémoire : Entretien en Belgique", "Cliquez pour retourner :", "Cliquer pour retourner")

    lessons_data = [
        {
            "order": 91,
            "data_lesson_id": "lesson-b1-subjonctif",
            "title_uk": "🎭 Умовний/суб'єктивний спосіб (Le Subjonctif Présent)",
            "title_ru": "🎭 Сослагательное наклонение (Le Subjonctif Présent)",
            "title_en": "🎭 The Subjunctive Mood (Le Subjonctif Présent)",
            "title_fr": "🎭 Le Subjonctif Présent (Volonté, obligation, émotion)",
            "content_html_ru": f"""
            <h2>Le Subjonctif — визитная карточка уровня B1</h2>
            <p><strong>Subjonctif</strong> выражает не сухой факт, а <strong>необходимость, желание, эмоцию, сомнение или цель</strong> — почти всегда после союза <strong>que</strong>.</p>
            <h3>1. 📐 Как образуется (95% глаголов)</h3>
            <p>Берём основу 3-го лица мн. ч. (<strong>ils</strong>) в Présent, убираем <em>-ent</em> и добавляем: <strong>-e, -es, -e, -ions, -iez, -ent</strong>.<br>
            <em>Ils parl-ent ➔ que je parl<strong>e</strong>, que tu parl<strong>es</strong>, que nous parl<strong>ions</strong>.</em></p>
            <h3>2. ⭐ Главные триггеры и исключения</h3>
            <div class="conjugation-grid">
                <div><strong>Триггеры:</strong><br><em>il faut que, je veux que, je suis content que, bien que, pour que, avant que</em></div>
                <div><strong>Топ-5 исключений:</strong><br><em>être → sois/soit</em> · <em>avoir → aie/ait</em><br><em>faire → fasse</em> · <em>aller → aille</em> · <em>pouvoir → puisse</em> · <em>savoir → sache</em></div>
            </div>
            {c1_ru}
            """,
            "content_html_uk": f"""
            <h2>Le Subjonctif — візитівка рівня B1</h2>
            <p><strong>Subjonctif</strong> виражає <strong>необхідність, бажання, емоцію, сумнів або мету</strong> після <strong>que</strong>.</p>
            <p><strong>Утворення:</strong> основа від <em>ils</em> (Présent) без <em>-ent</em> + <strong>-e, -es, -e, -ions, -iez, -ent</strong>.<br>
            <strong>Винятки:</strong> <em>être → sois, avoir → aie, faire → fasse, aller → aille, pouvoir → puisse, savoir → sache</em>.</p>
            {c1_uk}
            """,
            "content_html_en": f"""
            <h2>Le Subjonctif Présent — The Hallmark of B1 French</h2>
            <p>Use the <strong>Subjunctive</strong> after expressions of <strong>necessity, wish, emotion, doubt, or concession</strong> + <strong>que</strong> (<em>il faut que, je veux que, bien que, pour que</em>).</p>
            <p><strong>Formation:</strong> <em>ils</em>-stem + <strong>-e, -es, -e, -ions, -iez, -ent</strong>. Key irregulars: <em>sois, aie, fasse, aille, puisse, sache</em>.</p>
            {c1_en}
            """,
            "content_html_fr": f"""
            <h2>Le Subjonctif Présent (B1)</h2>
            <p>On l'emploie après <em>il faut que, vouloir que, être content que, bien que, pour que</em>. Radical de « ils » + <strong>-e, -es, -e, -ions, -iez, -ent</strong>. Irréguliers : <em>sois, aie, fasse, aille, puisse, sache</em>.</p>
            {c1_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильную форму: « Il faut que tu ___ à l'heure. » (être)",
                    "text_uk": "Оберіть правильну форму: « Il faut que tu ___ à l'heure. » (être)",
                    "text_en": "Choose the right form: 'Il faut que tu ___ à l'heure.' (être)",
                    "text_fr": "Complétez au subjonctif : « Il faut que tu ___ à l'heure. »",
                    "choices": [
                        ("sois", "sois", "sois", "sois", True),
                        ("es", "es", "es", "es", False),
                        ("seras", "seras", "seras", "seras", False),
                        ("étais", "étais", "étais", "étais", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск (faire): « Je veux qu'il ___ attention. »",
                    "text_uk": "Заповніть пропуск (faire): « Je veux qu'il ___ attention. »",
                    "text_en": "Fill in the blank (faire): 'Je veux qu'il ___ attention.'",
                    "text_fr": "Complétez : « Je veux qu'il ___ attention. »",
                    "choices": [
                        ("fasse", "fasse", "fasse", "fasse", True),
                        ("fait", "fait", "fait", "fait", False),
                        ("fera", "fera", "fera", "fera", False),
                        ("faisait", "faisait", "faisait", "faisait", False),
                    ],
                },
                {
                    "text_ru": "Какой союз ВСЕГДА требует Subjonctif?",
                    "text_uk": "Який сполучник ЗАВЖДИ вимагає Subjonctif?",
                    "text_en": "Which conjunction ALWAYS triggers the Subjunctive?",
                    "text_fr": "Quelle conjonction est toujours suivie du subjonctif ?",
                    "choices": [
                        ("bien que", "bien que", "bien que", "bien que", True),
                        ("parce que", "parce que", "parce que", "parce que", False),
                        ("pendant que", "pendant que", "pendant que", "pendant que", False),
                        ("je pense que", "je pense que", "je pense que", "je pense que", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск (pouvoir): « Pour que nous ___ réussir... »",
                    "text_uk": "Заповніть пропуск (pouvoir): « Pour que nous ___ réussir... »",
                    "text_en": "Fill in the blank (pouvoir): 'Pour que nous ___ réussir...'",
                    "text_fr": "Complétez : « Pour que nous ___ réussir... »",
                    "choices": [
                        ("puissions", "puissions", "puissions", "puissions", True),
                        ("pouvons", "pouvons", "pouvons", "pouvons", False),
                        ("pourrons", "pourrons", "pourrons", "pourrons", False),
                        ("pouvions", "pouvions", "pouvions", "pouvions", False),
                    ],
                },
            ],
        },
        {
            "order": 92,
            "data_lesson_id": "lesson-b1-plus-que-parfait",
            "title_uk": "🕰️ Передминулий час (Le Plus-que-parfait)",
            "title_ru": "🕰️ Предпрошедшее время (Le Plus-que-parfait)",
            "title_en": "🕰️ The Pluperfect Tense (Le Plus-que-parfait)",
            "title_fr": "🕰️ Le Plus-que-parfait (Antériorité dans le passé)",
            "content_html_ru": f"""
            <h2>Le Plus-que-parfait — событие, которое произошло РАНЬШЕ другого события в прошлом</h2>
            <div style="background:rgba(59,130,246,0.08); padding:14px; border-radius:12px; text-align:center; margin:14px 0;">
                <strong>AVOIR / ÊTRE (в Imparfait) + Participe Passé</strong>
            </div>
            <p><em>Quand je suis arrivé à la gare (2-е действие), le train <strong>était déjà parti</strong> (1-е действие, раньше!).</em></p>
            {c2_ru}
            """,
            "content_html_uk": f"""
            <h2>Le Plus-que-parfait — дія, що відбулася РАНІШЕ іншої дії в минулому</h2>
            <p><strong>Формула:</strong> <code>AVOIR / ÊTRE (в Imparfait) + Participe Passé</code>.<br>
            <em>Quand je suis arrivé, le train <strong>était déjà parti</strong>.</em></p>
            {c2_uk}
            """,
            "content_html_en": f"""
            <h2>Le Plus-que-parfait ("had done")</h2>
            <p><strong>Formula:</strong> <code>AVOIR / ÊTRE (Imparfait) + Participe Passé</code>. Describes an action completed <strong>before</strong> another past event.</p>
            {c2_en}
            """,
            "content_html_fr": f"""
            <h2>Le Plus-que-parfait (B1)</h2>
            <p><strong>Formation :</strong> auxiliaire <em>avoir</em> ou <em>être</em> à l'imparfait + participe passé. Exprime une action antérieure à une autre action passée.</p>
            {c2_fr}
            """,
            "questions": [
                {
                    "text_ru": "Заполните пропуск: « Quand je suis arrivé, Marie ___ déjà partie. »",
                    "text_uk": "Заповніть пропуск: « Quand je suis arrivé, Marie ___ déjà partie. »",
                    "text_en": "Fill in the blank: 'Quand je suis arrivé, Marie ___ déjà partie.'",
                    "text_fr": "Complétez au plus-que-parfait : « Marie ___ déjà partie. »",
                    "choices": [
                        ("était", "était", "était", "était", True),
                        ("avait", "avait", "avait", "avait", False),
                        ("est", "est", "est", "est", False),
                        ("a", "a", "a", "a", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск (manger): « Il n'avait pas faim parce qu'il ___ déjà ___. »",
                    "text_uk": "Заповніть пропуск (manger): « Il n'avait pas faim parce qu'il ___ déjà ___. »",
                    "text_en": "Fill in the blank: 'Il n'avait pas faim parce qu'il ___ déjà ___.'",
                    "text_fr": "Complétez : « Il n'avait pas faim parce qu'il ___ déjà ___. »",
                    "choices": [
                        ("avait / mangé", "avait / mangé", "avait / mangé", "avait / mangé", True),
                        ("a / mangé", "a / mangé", "a / mangé", "a / mangé", False),
                        ("était / mangé", "était / mangé", "était / mangé", "était / mangé", False),
                        ("aurait / mangé", "aurait / mangé", "aurait / mangé", "aurait / mangé", False),
                    ],
                },
                {
                    "text_ru": "Для чего используется Plus-que-parfait?",
                    "text_uk": "Для чого вживається Plus-que-parfait?",
                    "text_en": "When do we use the Plus-que-parfait?",
                    "text_fr": "Quel est le rôle principal du plus-que-parfait ?",
                    "choices": [
                        ("Для действия, случившегося РАНЬШЕ другого действия в прошлом", "Для дії, що сталася РАНІШЕ іншої дії в минулому", "For an action that happened BEFORE another past action", "Pour exprimer une action antérieure à une autre au passé", True),
                        ("Для ближайшего будущего", "Для найближчого майбутнього", "For near future", "Pour le futur proche", False),
                        ("Для приказов и советов", "Для наказів і порад", "For orders and advice", "Pour donner un ordre", False),
                        ("Для действий прямо сейчас", "Для дій прямо зараз", "For actions right now", "Pour le présent continu", False),
                    ],
                },
                {
                    "text_ru": "Выберите правильную форму (oublier): « Nous ___ nos billets à la maison. »",
                    "text_uk": "Оберіть правильну форму (oublier): « Nous ___ nos billets à la maison. »",
                    "text_en": "Choose the right form: 'Nous ___ nos billets à la maison.'",
                    "text_fr": "Complétez au plus-que-parfait : « Nous ___ nos billets. »",
                    "choices": [
                        ("avions oublié", "avions oublié", "avions oublié", "avions oublié", True),
                        ("avons oublié", "avons oublié", "avons oublié", "avons oublié", False),
                        ("étions oublié", "étions oublié", "étions oublié", "étions oublié", False),
                        ("aurions oublié", "aurions oublié", "aurions oublié", "aurions oublié", False),
                    ],
                },
            ],
        },
        {
            "order": 93,
            "data_lesson_id": "lesson-b1-conditionnel-passe",
            "title_uk": "💭 Жалі та гіпотези (Le Conditionnel Passé та Si)",
            "title_ru": "💭 Сожаления и гипотезы (Le Conditionnel Passé и Si)",
            "title_en": "💭 Regrets & Hypotheses (Le Conditionnel Passé & Si)",
            "title_fr": "💭 Le Conditionnel Passé et les hypothèses avec « Si »",
            "content_html_ru": f"""
            <h2>Как выразить сожаление о прошлом и нереальную гипотезу (B1)</h2>
            <div class="conjugation-grid">
                <div><strong>Гипотеза о настоящем:</strong><br><em>Si + Imparfait ➔ Conditionnel Présent</em><br>Si j'avais le temps, je voyagerais.</div>
                <div><strong>Гипотеза о прошлом (уже не изменить):</strong><br><em>Si + Plus-que-parfait ➔ Conditionnel Passé</em><br>Si j'avais su, je serais venu !</div>
            </div>
            <p><strong>Формула Conditionnel Passé:</strong> <em>avoir / être в Conditionnel Présent (aurais / serais...) + Participe Passé</em>. Незаменимо для сожалений: <em>J'aurais dû...</em> (Мне следовало бы...), <em>J'aurais aimé...</em> (Я бы хотел...).</p>
            {c3_ru}
            """,
            "content_html_uk": f"""
            <h2>Як висловити жаль про минуле та гіпотезу (B1)</h2>
            <p>• <strong>Теперішнє:</strong> <em>Si + Imparfait ➔ Conditionnel Présent</em>.<br>
            • <strong>Минуле:</strong> <em>Si + Plus-que-parfait ➔ Conditionnel Passé</em> (<em>aurais/serais + participe passé</em>).</p>
            {c3_uk}
            """,
            "content_html_en": f"""
            <h2>Regrets & Hypothetical Si-Clauses (B1)</h2>
            <p>• Present hypothetical: <em>Si + Imparfait ➔ Conditionnel Présent</em>.<br>
            • Past hypothetical / regret: <em>Si + Plus-que-parfait ➔ Conditionnel Passé</em> (<em>J'aurais dû, Si j'avais su, je serais venu</em>).</p>
            {c3_en}
            """,
            "content_html_fr": f"""
            <h2>Le Conditionnel Passé et les hypothèses avec « Si »</h2>
            <p><strong>Conditionnel passé :</strong> <em>aurais / serais + participe passé</em> (regret, reproche, hypothèse non réalisée dans le passé).</p>
            {c3_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильную пару времён: « Si j'___ riche, j'___ une maison à Bruges. »",
                    "text_uk": "Оберіть правильну пару часів: « Si j'___ riche, j'___ une maison à Bruges. »",
                    "text_en": "Choose the right tense pair: 'Si j'___ riche, j'___ une maison à Bruges.'",
                    "text_fr": "Complétez : « Si j'___ riche, j'___ une maison à Bruges. »",
                    "choices": [
                        ("étais / achèterais", "étais / achèterais", "étais / achèterais", "étais / achèterais", True),
                        ("serais / achèterais", "serais / achèterais", "serais / achèterais", "serais / achèterais", False),
                        ("suis / achèterais", "suis / achèterais", "suis / achèterais", "suis / achèterais", False),
                        ("étais / achète", "étais / achète", "étais / achète", "étais / achète", False),
                    ],
                },
                {
                    "text_ru": "Как сказать «Мне следовало бы позвонить раньше» (сожаление)?",
                    "text_uk": "Як сказати «Мені варто було зателефонувати раніше»?",
                    "text_en": "How do you say 'I should have called earlier'?",
                    "text_fr": "Comment exprimer un regret avec « devoir » ?",
                    "choices": [
                        ("J'aurais dû appeler plus tôt.", "J'aurais dû appeler plus tôt.", "J'aurais dû appeler plus tôt.", "J'aurais dû appeler plus tôt.", True),
                        ("Je devais appeler plus tôt.", "Je devais appeler plus tôt.", "Je devais appeler plus tôt.", "Je devais appeler plus tôt.", False),
                        ("J'avais dû appeler plus tôt.", "J'avais dû appeler plus tôt.", "J'avais dû appeler plus tôt.", "J'avais dû appeler plus tôt.", False),
                        ("Je serais dû appeler plus tôt.", "Je serais dû appeler plus tôt.", "Je serais dû appeler plus tôt.", "Je serais dû appeler plus tôt.", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « Si j'avais su, je ___ venu ! »",
                    "text_uk": "Заповніть пропуск: « Si j'avais su, je ___ venu ! »",
                    "text_en": "Fill in the blank: 'Si j'avais su, je ___ venu !'",
                    "text_fr": "Complétez : « Si j'avais su, je ___ venu ! »",
                    "choices": [
                        ("serais", "serais", "serais", "serais", True),
                        ("aurais", "aurais", "aurais", "aurais", False),
                        ("étais", "étais", "étais", "étais", False),
                        ("suis", "suis", "suis", "suis", False),
                    ],
                },
                {
                    "text_ru": "После « Si » можно ли ставить Conditionnel (например, *Si j'aurais su)?",
                    "text_uk": "Чи можна ставити Conditionnel одразу після « Si » (*Si j'aurais su)?",
                    "text_en": "Can you put Conditionnel directly after 'Si' (*Si j'aurais su)?",
                    "text_fr": "Peut-on mettre le conditionnel juste après « si » d'hypothèse ?",
                    "choices": [
                        ("Нет, никогда! (« Les si n'aiment pas les -rais »)", "Ні, ніколи! (« Les si n'aiment pas les -rais »)", "No, never! (Use Imparfait or Plus-que-parfait)", "Non, jamais ! (Imparfait ou Plus-que-parfait)", True),
                        ("Да, всегда", "Так, завжди", "Yes, always", "Oui, toujours", False),
                        ("Только с глаголом être", "Лише з дієсловом être", "Only with être", "Seulement avec être", False),
                        ("Только в Бельгии", "Лише в Бельгії", "Only in Belgium", "Seulement en Belgique", False),
                    ],
                },
            ],
        },
        {
            "order": 94,
            "data_lesson_id": "lesson-b1-relatifs-dont-lequel",
            "title_uk": "🔗 Складні відносні займенники (Dont, Lequel, Ce qui / Ce que)",
            "title_ru": "🔗 Сложные относительные местоимения (Dont, Lequel, Ce qui / Ce que)",
            "title_en": "🔗 Advanced Relative Pronouns (Dont, Lequel, Ce qui / Ce que)",
            "title_fr": "🔗 Les pronoms relatifs B1 (Dont, Lequel, Ce qui / Ce que)",
            "content_html_ru": f"""
            <h2>DONT, LEQUEL и CE QUI / CE QUE — свободная связанная речь B1</h2>
            <div class="conjugation-grid">
                <div><strong>DONT</strong> = заменяет <strong>DE + сущ.</strong><br><em>parler de, avoir besoin de, être fier de, rêver de</em><br>Le film <strong>dont</strong> je parle.</div>
                <div><strong>CE QUI / CE QUE / CE DONT</strong> = «то, что...»<br><em><strong>Ce qui</strong> m'intéresse, c'est...</em><br><em><strong>Ce que</strong> je veux, c'est...</em></div>
                <div><strong>LEQUEL / LAQUELLE</strong> (после предлога)<br><em>La raison <strong>pour laquelle</strong> je suis ici.</em></div>
            </div>
            {c4_ru}
            """,
            "content_html_uk": f"""
            <h2>DONT, LEQUEL та CE QUI / CE QUE (рівень B1)</h2>
            <p><strong>DONT</strong> замінює <em>DE + іменник</em>; <strong>CE QUI/QUE/DONT</strong> = «те, що...»; <strong>LEQUEL/LAQUELLE</strong> — після прийменників (<em>pour laquelle, sur lequel</em>).</p>
            {c4_uk}
            """,
            "content_html_en": f"""
            <h2>Dont, Lequel & Ce qui / Ce que (B1)</h2>
            <p><strong>DONT</strong> replaces <em>de + noun</em>; <strong>CE QUI/QUE/DONT</strong> = "what / that which"; <strong>LEQUEL/LAQUELLE</strong> follows prepositions (<em>pour laquelle</em>).</p>
            {c4_en}
            """,
            "content_html_fr": f"""
            <h2>Dont, Lequel et Ce qui / Ce que (B1)</h2>
            <p><strong>DONT</strong> remplace un complément introduit par <em>de</em>. <strong>CE QUI / CE QUE / CE DONT</strong> mettent en relief une idée.</p>
            {c4_fr}
            """,
            "questions": [
                {
                    "text_ru": "Заполните пропуск (avoir besoin DE): « Voici le dictionnaire ___ j'ai besoin. »",
                    "text_uk": "Заповніть пропуск (avoir besoin DE): « Voici le dictionnaire ___ j'ai besoin. »",
                    "text_en": "Fill in the blank: 'Voici le dictionnaire ___ j'ai besoin.'",
                    "text_fr": "Complétez : « Voici le dictionnaire ___ j'ai besoin. »",
                    "choices": [
                        ("dont", "dont", "dont", "dont", True),
                        ("que", "que", "que", "que", False),
                        ("qui", "qui", "qui", "qui", False),
                        ("où", "où", "où", "où", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « ___ me plaît à Bruxelles, c'est l'architecture. »",
                    "text_uk": "Заповніть пропуск: « ___ me plaît à Bruxelles, c'est l'architecture. »",
                    "text_en": "Fill in the blank: '___ me plaît à Bruxelles, c'est l'architecture.'",
                    "text_fr": "Complétez : « ___ me plaît à Bruxelles, c'est l'architecture. »",
                    "choices": [
                        ("Ce qui", "Ce qui", "Ce qui", "Ce qui", True),
                        ("Ce que", "Ce que", "Ce que", "Ce que", False),
                        ("Ce dont", "Ce dont", "Ce dont", "Ce dont", False),
                        ("Lequel", "Lequel", "Lequel", "Lequel", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск (la raison — жен. род): « C'est la raison pour ___ j'apprends le français. »",
                    "text_uk": "Заповніть пропуск (la raison — жін. рід): « C'est la raison pour ___ j'apprends le français. »",
                    "text_en": "Fill in the blank: 'C'est la raison pour ___ j'apprends le français.'",
                    "text_fr": "Complétez : « C'est la raison pour ___ j'apprends le français. »",
                    "choices": [
                        ("laquelle", "laquelle", "laquelle", "laquelle", True),
                        ("lequel", "lequel", "lequel", "lequel", False),
                        ("lesquelles", "lesquelles", "lesquelles", "lesquelles", False),
                        ("dont", "dont", "dont", "dont", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « Dis-moi ___ tu veux faire ce week-end. »",
                    "text_uk": "Заповніть пропуск: « Dis-moi ___ tu veux faire ce week-end. »",
                    "text_en": "Fill in the blank: 'Dis-moi ___ tu veux faire ce week-end.'",
                    "text_fr": "Complétez : « Dis-moi ___ tu veux faire ce week-end. »",
                    "choices": [
                        ("ce que", "ce que", "ce que", "ce que", True),
                        ("ce qui", "ce qui", "ce qui", "ce qui", False),
                        ("ce dont", "ce dont", "ce dont", "ce dont", False),
                        ("dont", "dont", "dont", "dont", False),
                    ],
                },
            ],
        },
        {
            "order": 95,
            "data_lesson_id": "lesson-b1-voix-passive",
            "title_uk": "🔄 Пасивний стан (La Voix Passive)",
            "title_ru": "🔄 Пассивный залог (La Voix Passive)",
            "title_en": "🔄 The Passive Voice (La Voix Passive)",
            "title_fr": "🔄 La Voix Passive (Être + participe passé)",
            "content_html_ru": f"""
            <h2>La Voix Passive — новости, официальные тексты и отчёты (B1)</h2>
            <p><strong>Формула:</strong> <strong>ÊTRE (в нужном времени) + Participe Passé</strong> (всегда согласуется с подлежащим в роде и числе!) + <strong>par</strong> (кем выполнено).</p>
            <p><strong>Совет для живой речи:</strong> если исполнитель не важен, французы часто заменяют пассив на <strong>ON</strong>: <em>En Belgique, on parle français, néerlandais et allemand.</em></p>
            {c5_ru}
            """,
            "content_html_uk": f"""
            <h2>La Voix Passive (рівень B1)</h2>
            <p><strong>Формула:</strong> <em>ÊTRE (у потрібному часі) + Participe Passé</em> (обов'язкове узгодження!) + <em>par</em>. В усному мовленні часто замінюється на <strong>on</strong>.</p>
            {c5_uk}
            """,
            "content_html_en": f"""
            <h2>The Passive Voice (La Voix Passive)</h2>
            <p><strong>Formula:</strong> <code>ÊTRE (in target tense) + Past Participle (agrees with subject) + par</code>. In everyday speech, French often uses <strong>on</strong> instead.</p>
            {c5_en}
            """,
            "content_html_fr": f"""
            <h2>La Voix Passive (B1)</h2>
            <p><strong>Formation :</strong> <em>être + participe passé</em> (accord obligatoire avec le sujet). À l'oral, on privilégie souvent le pronom <strong>on</strong>.</p>
            {c5_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильное согласование: « Les lettres ont été ___ ce matin. » (envoyer)",
                    "text_uk": "Оберіть правильне узгодження: « Les lettres ont été ___ ce matin. »",
                    "text_en": "Choose the right agreement: 'Les lettres ont été ___ ce matin.'",
                    "text_fr": "Accordez le participe passé : « Les lettres ont été ___ ce matin. »",
                    "choices": [
                        ("envoyées", "envoyées", "envoyées", "envoyées", True),
                        ("envoyé", "envoyé", "envoyé", "envoyé", False),
                        ("envoyés", "envoyés", "envoyés", "envoyés", False),
                        ("envoyée", "envoyée", "envoyée", "envoyée", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск (Passé Composé пассива): « Ce pont ___ construit en 1880. »",
                    "text_uk": "Заповніть пропуск: « Ce pont ___ construit en 1880. »",
                    "text_en": "Fill in the blank: 'Ce pont ___ construit en 1880.'",
                    "text_fr": "Complétez au passé composé passif : « Ce pont ___ construit en 1880. »",
                    "choices": [
                        ("a été", "a été", "a été", "a été", True),
                        ("est été", "est été", "est été", "est été", False),
                        ("sera", "sera", "sera", "sera", False),
                        ("avait", "avait", "avait", "avait", False),
                    ],
                },
                {
                    "text_ru": "Какой предлог обычно вводит исполнителя действия в пассиве?",
                    "text_uk": "Який прийменник зазвичай вводить виконавця дії в пасиві?",
                    "text_en": "Which preposition usually introduces the agent in passive voice?",
                    "text_fr": "Quelle préposition introduit généralement le complément d'agent ?",
                    "choices": [
                        ("par", "par", "par", "par", True),
                        ("avec", "avec", "avec", "avec", False),
                        ("chez", "chez", "chez", "chez", False),
                        ("dans", "dans", "dans", "dans", False),
                    ],
                },
                {
                    "text_ru": "Как звучит естественная устная замена для « Le français est parlé ici »?",
                    "text_uk": "Як звучить природна усна заміна для « Le français est parlé ici »?",
                    "text_en": "What is the natural spoken alternative to 'Le français est parlé ici'?",
                    "text_fr": "Quelle est l'alternative naturelle à l'oral ?",
                    "choices": [
                        ("On parle français ici.", "On parle français ici.", "On parle français ici.", "On parle français ici.", True),
                        ("Il parle français ici.", "Il parle français ici.", "Il parle français ici.", "Il parle français ici.", False),
                        ("Nous parlons été français.", "Nous parlons été français.", "Nous parlons été français.", "Nous parlons été français.", False),
                        ("C'est parlé français ici.", "C'est parlé français ici.", "C'est parlé français ici.", "C'est parlé français ici.", False),
                    ],
                },
            ],
        },
        {
            "order": 96,
            "data_lesson_id": "lesson-b1-pro-belgium",
            "title_uk": "💼 Ділова французька та співбесіда в Бельгії (B1)",
            "title_ru": "💼 Деловой французский и собеседование в Бельгии (B1)",
            "title_en": "💼 Business French & Job Interviews in Belgium (B1)",
            "title_fr": "💼 Français professionnel et entretien d'embauche en Belgique (B1)",
            "content_html_ru": f"""
            <h2>Как уверенно пройти собеседование в Бельгии на уровне B1</h2>
            <div class="conjugation-grid">
                <div><strong>Представить опыт:</strong><br><em>J'ai travaillé pendant 3 ans comme... Je suis spécialisé(e) dans...</em></div>
                <div><strong>Сильные стороны:</strong><br><em>Je suis rigoureux(se), autonome, organisé(e) et j'aime travailler en équipe.</em></div>
                <div><strong>Условия в Бельгии 🇧🇪:</strong><br><em>CDI / CDD, télétravail, chèques-repas, abonnement STIB/SNCB, assurance hospitalisation</em></div>
            </div>
            {c6_ru}
            """,
            "content_html_uk": f"""
            <h2>Як впевнено пройти співбесіду в Бельгії на рівні B1</h2>
            <p><strong>Досвід:</strong> <em>J'ai travaillé pendant 3 ans comme...</em> · <strong>Умови в Бельгії 🇧🇪:</strong> <em>CDI/CDD, télétravail, chèques-repas, abonnement STIB/SNCB</em>.</p>
            {c6_uk}
            """,
            "content_html_en": f"""
            <h2>Acing a Job Interview in Belgium (B1)</h2>
            <p>Key Belgian workplace terms: <em>entretien d'embauche, CDI/CDD, télétravail, chèques-repas, écochèques, assurance hospitalisation</em>.</p>
            {c6_en}
            """,
            "content_html_fr": f"""
            <h2>Réussir un entretien d'embauche en Belgique (B1)</h2>
            <p>Présenter son parcours, ses points forts (<em>autonome, rigoureux, polyvalent</em>) et négocier le package salarial belge (<em>CDI, télétravail, chèques-repas</em>).</p>
            {c6_fr}
            """,
            "questions": [
                {
                    "text_ru": "Что означает « un CDI » в Бельгии и Франции?",
                    "text_uk": "Що означає « un CDI » у Бельгії та Франції?",
                    "text_en": "What does 'un CDI' stand for?",
                    "text_fr": "Que signifie « un CDI » ?",
                    "choices": [
                        ("Бессрочный трудовой контракт", "Безстроковий трудовий контракт", "Permanent employment contract", "Contrat à durée indéterminée", True),
                        ("Стажировка на 1 месяц", "Стажування на 1 місяць", "1-month internship", "Stage d'un mois", False),
                        ("Резюме", "Резюме", "Resume / CV", "Curriculum vitae", False),
                        ("Отпуск по болезни", "Лікарняний", "Sick leave", "Congé maladie", False),
                    ],
                },
                {
                    "text_ru": "Что такое « les chèques-repas » в бельгийском соцпакете?",
                    "text_uk": "Що таке « les chèques-repas » у бельгійському соцпакеті?",
                    "text_en": "What are 'les chèques-repas' in Belgium?",
                    "text_fr": "Que sont « les chèques-repas » en Belgique ?",
                    "choices": [
                        ("Талоны/карта на питание от работодателя", "Талони/картка на харчування від роботодавця", "Meal vouchers provided by the employer", "Un avantage extra-légal pour payer ses repas/courses", True),
                        ("Билет на поезд SNCB", "Квиток на поїзд SNCB", "SNCB train ticket", "Un titre de transport", False),
                        ("Налоговая декларация", "Податкова декларація", "Tax declaration", "Une déclaration fiscale", False),
                        ("Собеседование", "Співбесіда", "Job interview", "Un entretien d'embauche", False),
                    ],
                },
                {
                    "text_ru": "Как сказать «удалённая работа» по-французски?",
                    "text_uk": "Як сказати «дистанційна робота» французькою?",
                    "text_en": "How do you say 'remote work' in French?",
                    "text_fr": "Quel mot désigne le travail à distance depuis chez soi ?",
                    "choices": [
                        ("Le télétravail", "Le télétravail", "Le télétravail", "Le télétravail", True),
                        ("Le chômage", "Le chômage", "Le chômage", "Le chômage", False),
                        ("Le stage", "Le stage", "Le stage", "Le stage", False),
                        ("La retraite", "La retraite", "La retraite", "La retraite", False),
                    ],
                },
                {
                    "text_ru": "Как по-французски «собеседование при приёме на работу»?",
                    "text_uk": "Як французькою «співбесіда при прийомі на роботу»?",
                    "text_en": "How do you say 'job interview' in French?",
                    "text_fr": "Comment appelle-t-on la rencontre avec un recruteur ?",
                    "choices": [
                        ("Un entretien d'embauche", "Un entretien d'embauche", "Un entretien d'embauche", "Un entretien d'embauche", True),
                        ("Une lettre de motivation", "Une lettre de motivation", "Une lettre de motivation", "Une lettre de motivation", False),
                        ("Un congé payé", "Un congé payé", "Un congé payé", "Un congé payé", False),
                        ("Un bilan de santé", "Un bilan de santé", "Un bilan de santé", "Un bilan de santé", False),
                    ],
                },
            ],
        },
    ]

    for l_data in lessons_data:
        lesson, l_created = Lesson.objects.update_or_create(
            data_lesson_id=l_data["data_lesson_id"],
            defaults={
                "topic": topic_b1,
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
        print(f"  Lesson {'created' if l_created else 'updated'}: [{lesson.order}] {lesson.data_lesson_id}")
        lesson.questions.all().delete()
        for q_idx, q_data in enumerate(l_data["questions"], start=1):
            q = Question.objects.create(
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
                    question=q,
                    text=c_uk,
                    text_uk=c_uk,
                    text_ru=c_ru,
                    text_en=c_en,
                    text_fr=c_fr,
                    is_correct=is_corr,
                )


if __name__ == "__main__":
    seed_b1_module()
    print("CEFR B1 Foundation Module (6 lessons) seeded successfully!")
