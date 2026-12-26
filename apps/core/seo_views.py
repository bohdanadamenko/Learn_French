"""High-intent SEO landing pages with OpenGraph and JSON-LD structured data."""
import json
from django.shortcuts import render
from django.urls import reverse
from django.utils.translation import gettext as _


def _build_guide_context(request, slug: str, config: dict) -> dict:
    canonical_url = request.build_absolute_uri(request.path)
    faq_entities = [
        {
            "@type": "Question",
            "name": str(item['q']),
            "acceptedAnswer": {
                "@type": "Answer",
                "text": str(item['a']),
            },
        }
        for item in config['faqs']
    ]
    json_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Course",
                "name": str(config['title']),
                "description": str(config['meta_description']),
                "url": canonical_url,
                "inLanguage": ["fr", "uk", "ru", "en"],
                "provider": {
                    "@type": "Organization",
                    "name": "FrenchLessons (learn-french.be)",
                    "sameAs": "https://www.learn-french.be",
                },
            },
            {
                "@type": "FAQPage",
                "mainEntity": faq_entities,
            },
        ],
    }
    return {
        'slug': slug,
        'title': config['title'],
        'subtitle': config['subtitle'],
        'meta_description': config['meta_description'],
        'badge': config['badge'],
        'highlights': config['highlights'],
        'cta_primary_label': config['cta_primary_label'],
        'cta_primary_url': config['cta_primary_url'],
        'cta_secondary_label': config['cta_secondary_label'],
        'cta_secondary_url': config['cta_secondary_url'],
        'faqs': config['faqs'],
        'canonical_url': canonical_url,
        'json_ld': json.dumps(json_ld, ensure_ascii=False),
    }


def seo_belgian_french(request):
    ctx = _build_guide_context(request, 'belgian-french', {
        'badge': _('Бельгийский французский · Гайд'),
        'title': _('Бельгийский французский: словарь, отличия и реальная речь'),
        'subtitle': _(
            'Чем французский в Брюсселе и Валлонии отличается от парижского: числа septante и nonante, '
            'приёмы пищи, повседневные бельгицизмы и живые диалоги.'
        ),
        'meta_description': _(
            'Полный гид по бельгийскому французскому: septante, nonante, déjeuner/dîner/souper, GSM, kot, '
            'friterie и бесплатные интерактивные уроки A1–A2 на learn-french.be.'
        ),
        'highlights': [
            {
                'title': _('Числа: septante и nonante'),
                'body': _('В Бельгии вместо soixante-dix (70) и quatre-vingt-dix (90) говорят просто septante и nonante. В курсе есть отдельный урок и квизы на эту тему.'),
            },
            {
                'title': _('Завтрак, обед и ужин'),
                'body': _('В Бельгии déjeuner — это завтрак, dîner — обед в полдень, а souper — вечерний ужин. Плюс культовые слова: un GSM (телефон), un kot (студенческое жильё), un pistolet (булочка).'),
            },
            {
                'title': _('Вежливость и живые выражения'),
                'body': _('Фразы «s’il vous plaît» при передаче предмета, «il drache» (льёт ливень), «avoir une brique dans le ventre» и тренажёр бельгийских диалогов.'),
            },
        ],
        'cta_primary_label': _('Открыть урок о бельгицизмах'),
        'cta_primary_url': reverse('core:lesson_detail', kwargs={'lesson_slug': 'lesson-be'}),
        'cta_secondary_label': _('Тренажёр диалогов'),
        'cta_secondary_url': reverse('core:dialogue_trainer'),
        'faqs': [
            {
                'q': _('Нужно ли отдельно учить бельгийский французский?'),
                'a': _('Грамматика на 99% совпадает со стандартным французским, но знание бельгийских чисел, бытовых слов и административных терминов сильно облегчает жизнь в Брюсселе и Валлонии.'),
            },
            {
                'q': _('Сколько стоит доступ к урокам A1–A2?'),
                'a': _('Все 90 уроков программы A1–A2, флеш-карточки, квизы и базовые тренажёры открыты бесплатно на 4 языках (украинский, русский, английский, французский).'),
            },
        ],
    })
    return render(request, 'core/seo_guide.html', ctx)


def seo_delf_prep(request):
    ctx = _build_guide_context(request, 'delf-a1-a2', {
        'badge': _('Экзамены CEFR · DELF A1 / A2'),
        'title': _('Подготовка к DELF A1 и DELF A2 онлайн'),
        'subtitle': _(
            'Пошаговая программа из 90 бесплатных уроков, таймерные пробники DELF A1/A2, '
            'тренажёр аудирования и произношения и именные сертификаты.'
        ),
        'meta_description': _(
            'Подготовка к DELF A1 и A2 онлайн: 90 бесплатных уроков, 700+ вопросов квизов, '
            'пробные экзамены DELF с таймером и тренажёр произношения.'
        ),
        'highlights': [
            {
                'title': _('100% покрытие программы A1–A2'),
                'body': _('Все времена (Présent, Passé Composé, Imparfait, Futur Proche, Futur Simple, Conditionnel), артикли, местоимения COD/COI/Y/EN и повседневная лексика.'),
            },
            {
                'title': _('Пробные экзамены и тест уровня'),
                'body': _('Проверьте свой текущий уровень за 3 минуты и потренируйтесь в формате реального экзамена DELF A1 или A2 с ограничением по времени.'),
            },
            {
                'title': _('Аудирование, произношение и карточки SRS'),
                'body': _('Закрепляйте слова по алгоритму интервального повторения SM-2 и тренируйте понимание речи на слух и произношение прямо в браузере.'),
            },
        ],
        'cta_primary_label': _('Пройти тест уровня'),
        'cta_primary_url': reverse('core:placement_test'),
        'cta_secondary_label': _('Пробник DELF A1'),
        'cta_secondary_url': reverse('core:delf_mock', kwargs={'level': 'a1'}),
        'faqs': [
            {
                'q': _('Сколько баллов нужно для сдачи DELF A1 или A2?'),
                'a': _('Для успешной сдачи необходимо набрать минимум 50 из 100 баллов (и не ниже 5 из 25 по каждому из 4 навыков).'),
            },
            {
                'q': _('Можно ли готовиться к DELF с преподавателем на платформе?'),
                'a': _('Да — учителя могут создать класс за 30 секунд, назначать уроки как домашние задания и проверять письменные работы студентов.'),
            },
        ],
    })
    return render(request, 'core/seo_guide.html', ctx)


def seo_french_belgium(request):
    ctx = _build_guide_context(request, 'french-for-belgium', {
        'badge': _('Жизнь и интеграция в Бельгии'),
        'title': _('Французский для жизни, работы и документов в Бельгии'),
        'subtitle': _(
            'Практический курс для переехавших в Бельгию: коммуна и domiciliation, договор аренды (bail), '
            'врач и Mutuelle, банк (Bancontact), транспорт (STIB/SNCB) и поиск работы (Actiris/Forem).'
        ),
        'meta_description': _(
            'Практический французский для жизни в Бельгии: коммуна, аренда жилья, Mutuelle, '
            'Bancontact, STIB, Actiris/Forem — бесплатные уроки и ролевые диалоги.'
        ),
        'highlights': [
            {
                'title': _('Администрация и жильё'),
                'body': _('Готовые диалоги и словарь для записи в коммуну, проверки адреса (domiciliation), подписания договора аренды (bail), описи квартиры (état des lieux) и залога.'),
            },
            {
                'title': _('Медицина, банк и транспорт'),
                'body': _('Как записаться к врачу-терапевту, оформить возмещение в Mutuelle, оплатить счёт по communication structurée и пользоваться картой MOBIB в STIB и SNCB.'),
            },
            {
                'title': _('Работа и собеседования'),
                'body': _('Регистрация в Actiris и Forem, типы контрактов CDI/CDD, chèques-repas и практика ответов на собеседовании в тренажёре диалогов.'),
            },
        ],
        'cta_primary_label': _('Начать бельгийский модуль'),
        'cta_primary_url': reverse('core:lesson_detail', kwargs={'lesson_slug': 'lesson-commune'}),
        'cta_secondary_label': _('Потренировать произношение'),
        'cta_secondary_url': reverse('core:speech_trainer'),
        'faqs': [
            {
                'q': _('Подойдёт ли курс, если я начинаю с нуля?'),
                'a': _('Да, курс начинается с алфавита и базовых фраз A1 и плавно ведёт к уверенному общению в реальных бельгийских ситуациях уровня A2 и B1.'),
            },
            {
                'q': _('На каких языках доступны объяснения?'),
                'a': _('Платформа полностью переведена на украинский, русский, английский и французский языки — язык интерфейса и уроков можно переключать в любой момент.'),
            },
        ],
    })
    return render(request, 'core/seo_guide.html', ctx)
