"""Automated quality assurance tests: routes, 4-language translations, and lesson HTML integrity."""
import json
import re
from pathlib import Path

from django.conf import settings
from django.test import Client, TestCase


class PlatformQualityTests(TestCase):
    def setUp(self):
        self.client = Client(HTTP_HOST='www.learn-french.be')

    def test_all_core_public_routes_return_200(self):
        routes = [
            '/',
            '/uk/',
            '/ru/',
            '/en/',
            '/fr/',
            '/pricing/',
            '/for-teachers/',
            '/verbs-trainer/',
            '/dialogue-trainer/',
            '/speech-trainer/',
            '/review/',
            '/sentence-builder/',
            '/delf-mock/a1/',
            '/delf-mock/a2/',
            '/delf-mock/b1/',
            '/legal/privacy/',
            '/legal/terms/',
            '/legal/refund/',
            '/placement-test/',
            '/guides/belgian-french/',
            '/guides/delf-a1-a2/',
            '/guides/french-for-belgium/',
            '/manifest.json',
            '/sw.js',
            '/robots.txt',
            '/auth/login/',
            '/auth/signup/',
        ]
        for url in routes:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200, f'Expected 200 for {url}, got {resp.status_code}')

    def test_all_four_locales_have_zero_untranslated_or_fuzzy(self):
        base = Path(settings.BASE_DIR) / 'locale'
        for lang in ('uk', 'ru', 'en', 'fr'):
            po_path = base / lang / 'LC_MESSAGES' / 'django.po'
            self.assertTrue(po_path.exists(), f'Missing {po_path}')
            blocks = po_path.read_text(encoding='utf-8').split('\n\n')
            bad = []
            for blk in blocks[1:]:
                if '#, fuzzy' in blk:
                    bad.append(f'FUZZY: {blk[:60]}')
                m = re.search(r'\nmsgstr "(.*?)"((?:\n".*?")*)$', blk, re.S)
                if m:
                    val = m.group(1) + ''.join(re.findall(r'"(.*?)"', m.group(2)))
                    if val == '' and 'msgid ""' not in blk:
                        bad.append(f'EMPTY: {blk[:60]}')
            self.assertEqual(bad, [], f'Untranslated/fuzzy entries in {lang}: {bad[:5]}')

    def test_fixture_lessons_have_visual_cards_and_balanced_sections(self):
        fixture = Path(settings.BASE_DIR) / 'apps' / 'lessons' / 'fixtures' / 'initial_lessons.json'
        self.assertTrue(fixture.exists())
        data = json.loads(fixture.read_text(encoding='utf-8'))
        lessons = [obj for obj in data if obj.get('model') == 'lessons_app.lesson']
        self.assertGreaterEqual(len(lessons), 108)
        for obj in lessons:
            fields = obj['fields']
            slug = fields.get('data_lesson_id')
            for lang in ('ru', 'uk', 'en', 'fr'):
                html = fields.get(f'content_html_{lang}') or ''
                self.assertIn('vc-card', html, f'Missing vc-card in {slug} ({lang})')
                self.assertEqual(
                    html.count('<section'),
                    html.count('</section>'),
                    f'Unbalanced <section> in {slug} ({lang})',
                )

    def test_referral_signup_grants_14_days_pro_to_both_users(self):
        from django.contrib.auth import get_user_model
        User = get_user_model()
        inviter = User.objects.create_user(username='inviter1', email='inv1@example.com', password='Password123!')
        code = inviter.ensure_referral_code()
        self.assertFalse(inviter.is_pro)

        # Visit signup with ?ref=CODE then POST signup
        self.client.get(f'/auth/signup/?ref={code}')
        resp = self.client.post('/auth/signup/', {
            'username': 'friend99',
            'email': 'friend99@example.com',
            'role': 'student',
            'password1': 'StrongPass123!',
            'password2': 'StrongPass123!',
        })
        self.assertEqual(resp.status_code, 302)
        inviter.refresh_from_db()
        friend = User.objects.get(username='friend99')
        self.assertEqual(friend.referred_by_id, inviter.id)
        self.assertTrue(inviter.is_pro)
        self.assertTrue(friend.is_pro)

    def test_retention_cron_endpoint_is_protected(self):
        resp = self.client.get('/api/cron/retention/')
        self.assertIn(resp.status_code, (401, 503))
