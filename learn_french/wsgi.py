"""
WSGI config for learn_french project.

It exposes the WSGI callable as a module-level variable named ``application``.
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learn_french.settings')

application = get_wsgi_application()

# Vercel WSGI entrypoint alias
app = application

# Only run heavy DB bootstrap/sync on Vercel when explicitly requested via env
# (RUN_DB_SYNC=1 or FORCE_RELOAD_FIXTURES=1) to avoid burning Neon Postgres quota on cold starts.
if (os.environ.get('VERCEL') or os.environ.get('AWS_LAMBDA_FUNCTION_NAME')) and (
    os.environ.get('RUN_DB_SYNC', '').lower() in ('1', 'true', 'yes')
    or os.environ.get('FORCE_RELOAD_FIXTURES', '').lower() in ('1', 'true', 'yes')
):
    from pathlib import Path
    from django.core.management import call_command

    migrate_marker = Path('/tmp') / '.db_migrated_v8'
    if not migrate_marker.exists():
        try:
            call_command('migrate', interactive=False)
            migrate_marker.touch()
        except Exception as e:
            print(f"Vercel migrate notice: {e}")

    try:
        call_command('loaddata', 'initial_lessons')
    except Exception as load_err:
        print(f"Content load notice: {load_err}")
