"""
WSGI config for learn_french project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.1/howto/deployment/wsgi/
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learn_french.settings')

application = get_wsgi_application()

# Vercel WSGI entrypoint alias
app = application

# Auto-initialize database on Vercel boot (both for SQLite and Neon PostgreSQL)
if os.environ.get('VERCEL') or os.environ.get('AWS_LAMBDA_FUNCTION_NAME'):
    from pathlib import Path
    from django.core.management import call_command

    # 1. Run migrations if not yet run on this container
    migrate_marker = Path('/tmp') / '.db_migrated_v7'
    if not migrate_marker.exists():
        try:
            call_command('migrate', interactive=False)
            migrate_marker.touch()
        except Exception as e:
            print(f"Vercel migrate notice: {e}")

    # 2. Seed lessons if Lesson table is empty, missing latest A1-A2/Noël curriculum, or forced
    try:
        from apps.lessons.models import Lesson
        from apps.quizzes.models import Question
        force_reload = os.environ.get('FORCE_RELOAD_FIXTURES', '').lower() in ('1', 'true', 'yes')
        noel_lesson = Lesson.objects.filter(data_lesson_id='lesson-noel-decorations').first()
        latest_a2_lesson = Lesson.objects.filter(data_lesson_id='lesson-b1-pro-belgium').first()
        lesson1 = Lesson.objects.filter(data_lesson_id='lesson1').first()
        lesson2 = Lesson.objects.filter(data_lesson_id='lesson2').first()
        lesson_er = Lesson.objects.filter(data_lesson_id='lesson-er-verbs').first()
        lesson3 = Lesson.objects.select_related('topic').filter(data_lesson_id='lesson3').first()
        needs_curriculum_sync = (
            noel_lesson is None
            or 'referrerpolicy' not in (noel_lesson.content_html_uk or '')
            or latest_a2_lesson is None
            or Lesson.objects.count() < 108
            or Question.objects.count() < 770
            or lesson2 is None
            or 'data-quiz-prep="v1"' not in (lesson2.content_html_ru or '')
            or lesson1 is None
            or 'самолёт' in (lesson1.content_html_uk or '')
            or 'data-first5-card="v1"' not in (lesson1.content_html_ru or '')
            or not Lesson.objects.filter(data_lesson_id='lesson-articles-basic', content_html_ru__contains='data-grammar-card="v1"').exists()
            or lesson_er is None
            or 'data-verb-diagram="v3"' not in (lesson_er.content_html_ru or '')
            or 'data-lesson-card="v3"' not in (lesson2.content_html_ru or '')
            or lesson3 is None
            or lesson3.topic.order != 3
            or 'data-verb-diagram="v4"' not in (lesson3.content_html_ru or '')
        )
        if force_reload or needs_curriculum_sync:
            try:
                call_command('loaddata', 'initial_lessons')
            except Exception:
                backup_file = Path(__file__).resolve().parent.parent / 'backup_data.json'
                if backup_file.exists():
                    call_command('loaddata', str(backup_file))
            print(f"Initialized lessons, count: {Lesson.objects.count()}")
    except Exception as load_err:
        print(f"Content load notice: {load_err}")

    # 3. Ensure admin permissions for configured owner emails
    try:
        from decouple import config
        from apps.users.models import User
        from django.db.models import Q
        admin_emails = [
            e.strip()
            for e in config('ADMIN_EMAILS', default='adamenko.bogdan@gmail.com').split(',')
            if e.strip()
        ]
        query = Q(username__iexact='Bohdan')
        for em in admin_emails:
            query |= Q(email__iexact=em)
        User.objects.filter(query).update(is_staff=True, is_superuser=True)
    except Exception as admin_err:
        print(f"Admin init warning: {admin_err}")

    # 4. Initialize Site and SocialApp for Google OAuth if env vars present
    google_client_id = os.environ.get('GOOGLE_CLIENT_ID')
    google_secret = os.environ.get('GOOGLE_CLIENT_SECRET')
    if google_client_id and google_secret:
        try:
            from django.contrib.sites.models import Site
            from allauth.socialaccount.models import SocialApp
            site, _ = Site.objects.get_or_create(id=1, defaults={'domain': 'www.learn-french.be', 'name': 'FrenchLessons'})
            if site.domain == 'example.com':
                site.domain = 'www.learn-french.be'
                site.name = 'FrenchLessons'
                site.save()
            app, _ = SocialApp.objects.get_or_create(
                provider='google',
                defaults={
                    'name': 'FrenchLessons',
                    'client_id': google_client_id,
                    'secret': google_secret,
                }
            )
            app.client_id = google_client_id
            app.secret = google_secret
            app.sites.add(site)
            app.save()
        except Exception as app_err:
            print(f"Vercel SocialApp init warning: {app_err}")

