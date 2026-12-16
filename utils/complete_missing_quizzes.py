"""
Add multilingual quiz questions to the 3 lessons that lacked quizzes:
- lesson-video
- lesson-transport
- lesson-movies
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "learn_french.settings")
django.setup()

from apps.lessons.models import Lesson
from apps.quizzes.models import Question, Choice


MISSING_QUIZZES = {
    "lesson-video": [
        {
            "text_ru": "Что рекомендуется включить при просмотре французских видео для лучшего понимания?",
            "text_uk": "Що рекомендується увімкнути під час перегляду французьких відео для кращого розуміння?",
            "text_en": "What is recommended to turn on while watching French videos for better comprehension?",
            "text_fr": "Que conseille-t-on d'activer en regardant des vidéos en français ?",
            "choices": [
                ("Les sous-titres en français (французские субтитры)", "Les sous-titres en français (французькі субтитри)", "Les sous-titres en français (French subtitles)", "Les sous-titres en français", True),
                ("Le mode muet (беззвучный режим)", "Le mode muet (беззвучний режим)", "Le mode muet (mute mode)", "Le mode muet", False),
                ("La vitesse x3 (скорость x3)", "La vitesse x3 (швидкість x3)", "La vitesse x3 (3x speed)", "La vitesse x3", False),
            ],
        },
        {
            "text_ru": "Как по-французски сказать «Я смотрю видео на французском»?",
            "text_uk": "Як французькою сказати «Я дивлюся відео французькою»?",
            "text_en": "How do you say 'I am watching a video in French'?",
            "text_fr": "Quelle phrase est correcte pour parler d'une vidéo d'apprentissage ?",
            "choices": [
                ("Je regarde une vidéo en français", "Je regarde une vidéo en français", "Je regarde une vidéo en français", "Je regarde une vidéo en français", True),
                ("Je mange une vidéo en français", "Je mange une vidéo en français", "Je mange une vidéo en français", "Je mange une vidéo en français", False),
                ("Je dors une vidéo en français", "Je dors une vidéo en français", "Je dors une vidéo en français", "Je dors une vidéo en français", False),
            ],
        },
    ],
    "lesson-transport": [
        {
            "text_ru": "Как по-французски попросить «Один билет до Брюсселя»?",
            "text_uk": "Як французькою попросити «Один квиток до Брюсселя»?",
            "text_en": "How do you ask for 'One ticket to Brussels' in French?",
            "text_fr": "Comment demander un titre de transport pour aller à Bruxelles en train ?",
            "choices": [
                ("Un billet pour Bruxelles, s'il vous plaît", "Un billet pour Bruxelles, s'il vous plaît", "Un billet pour Bruxelles, s'il vous plaît", "Un billet pour Bruxelles, s'il vous plaît", True),
                ("Une table pour Bruxelles, s'il vous plaît", "Une table pour Bruxelles, s'il vous plaît", "Une table pour Bruxelles, s'il vous plaît", "Une table pour Bruxelles, s'il vous plaît", False),
                ("Une chambre pour Bruxelles, s'il vous plaît", "Une chambre pour Bruxelles, s'il vous plaît", "Une chambre pour Bruxelles, s'il vous plaît", "Une chambre pour Bruxelles, s'il vous plaît", False),
            ],
        },
        {
            "text_ru": "Какой предлог обычно используется с видами транспорта с крышей (поезд, автобус, машина)?",
            "text_uk": "Який прийменник зазвичай вживається з закритими видами транспорту (поїзд, автобус, авто)?",
            "text_en": "Which preposition is normally used with enclosed vehicles (train, bus, car)?",
            "text_fr": "Quelle préposition utilise-t-on devant « train », « bus » ou « voiture » ?",
            "choices": [
                ("en (en train, en bus, en voiture)", "en (en train, en bus, en voiture)", "en (en train, en bus, en voiture)", "en (en train, en bus, en voiture)", True),
                ("sur (sur train)", "sur (sur train)", "sur (sur train)", "sur (sur train)", False),
                ("sous (sous voiture)", "sous (sous voiture)", "sous (sous voiture)", "sous (sous voiture)", False),
            ],
        },
        {
            "text_ru": "Как спросить по-французски «Где находится вокзал?»",
            "text_uk": "Як запитати французькою «Де знаходиться вокзал?»",
            "text_en": "How do you ask 'Where is the train station?' in French?",
            "text_fr": "Comment demande-t-on le chemin de la gare ?",
            "choices": [
                ("Où est la gare ?", "Où est la gare ?", "Où est la gare ?", "Où est la gare ?", True),
                ("Qui est la gare ?", "Qui est la gare ?", "Qui est la gare ?", "Qui est la gare ?", False),
                ("Quand est la gare ?", "Quand est la gare ?", "Quand est la gare ?", "Quand est la gare ?", False),
            ],
        },
    ],
    "lesson-movies": [
        {
            "text_ru": "Как по-французски называется мультфильм?",
            "text_uk": "Як французькою мовою називається мультфільм?",
            "text_en": "What is the French term for an animated movie / cartoon?",
            "text_fr": "Comment appelle-t-on un film d'animation pour enfants ou adultes ?",
            "choices": [
                ("Un dessin animé", "Un dessin animé", "Un dessin animé", "Un dessin animé", True),
                ("Un journal télévisé", "Un journal télévisé", "Un journal télévisé", "Un journal télévisé", False),
                ("Un billet d'avion", "Un billet d'avion", "Un billet d'avion", "Un billet d'avion", False),
            ],
        },
        {
            "text_ru": "Что означает пометка « VOSTFR » в афише французского или бельгийского кинотеатра?",
            "text_uk": "Що означає позначка « VOSTFR » в афіші французького чи бельгійського кінотеатру?",
            "text_en": "What does 'VOSTFR' mean on a French or Belgian cinema listing?",
            "text_fr": "Que signifie l'abréviation « VOSTFR » au cinéma ?",
            "choices": [
                ("Оригинальная озвучка с французскими субтитрами", "Оригінальне озвучення з французькими субтитрами", "Original version with French subtitles", "Version originale sous-titrée en français", True),
                ("Билеты проданы", "Квитки продано", "Tickets sold out", "Tous les billets sont vendus", False),
                ("Сеанс только утром", "Сеанс лише вранці", "Morning screening only", "Séance uniquement le matin", False),
            ],
        },
    ],
}


def seed_missing_quizzes():
    for lesson_id, questions in MISSING_QUIZZES.items():
        lesson = Lesson.objects.filter(data_lesson_id=lesson_id).first()
        if not lesson:
            print(f"Lesson not found: {lesson_id}")
            continue
        lesson.questions.all().delete()
        for idx, q_data in enumerate(questions, start=1):
            q = Question.objects.create(
                lesson=lesson,
                order=idx,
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
        print(f"Seeded {len(questions)} questions for {lesson_id}")


if __name__ == "__main__":
    seed_missing_quizzes()
