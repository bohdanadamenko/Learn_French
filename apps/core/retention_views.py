"""Automated Welcome & Streak Retention emails + Vercel Cron endpoint (/api/cron/retention/)."""
from datetime import timedelta

from decouple import config
from django.conf import settings
from django.core.mail import send_mail
from django.http import JsonResponse
from django.utils import timezone

from apps.users.models import UserLearningStats


def send_welcome_email(user, request=None):
    """Best-effort welcome email sent on signup with personal referral link."""
    if not getattr(user, 'email', None):
        return False
    ref_code = user.ensure_referral_code()
    base_url = 'https://www.learn-french.be'
    if request is not None:
        try:
            base_url = request.build_absolute_uri('/').rstrip('/')
        except Exception:
            pass
    ref_link = f'{base_url}/auth/signup/?ref={ref_code}'
    subject = 'Bienvenue sur FrenchLessons (learn-french.be) !'
    body = (
        f'Bonjour {user.username},\n\n'
        'Добро пожаловать на FrenchLessons (learn-french.be)!\n'
        'Вам уже открыты 90 бесплатных уроков A1–A2, тренажёр глаголов, конструктор фраз и пробники DELF.\n\n'
        f'• Уроки: {base_url}/\n'
        f'• Тренажёр глаголов: {base_url}/verbs-trainer/\n'
        f'• Конструктор предложений: {base_url}/sentence-builder/\n\n'
        'Поделитесь вашей ссылкой с другом — вы оба получите +14 дней Pro бесплатно:\n'
        f'{ref_link}\n\n'
        'Bon apprentissage !\n'
        'Команда FrenchLessons'
    )
    try:
        send_mail(
            subject=subject,
            message=body,
            from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'no-reply@learn-french.be'),
            recipient_list=[user.email],
            fail_silently=True,
        )
        return True
    except Exception:
        return False


def retention_cron_view(request):
    """Protected cron endpoint for Vercel Schedules to remind users whose streak is at risk."""
    expected_secret = config('CRON_SECRET', default='').strip()
    auth_header = (request.META.get('HTTP_AUTHORIZATION') or '').strip()
    query_secret = (request.GET.get('secret') or '').strip()

    if not expected_secret:
        return JsonResponse({'ok': False, 'error': 'CRON_SECRET not configured'}, status=503)

    authorized = (
        auth_header == f'Bearer {expected_secret}'
        or query_secret == expected_secret
    )
    if not authorized:
        return JsonResponse({'ok': False, 'error': 'Unauthorized'}, status=401)

    today = timezone.localdate()
    yesterday = today - timedelta(days=1)
    three_days_ago = today - timedelta(days=3)

    # Users with active streak >= 2 who practiced yesterday (streak at risk today) OR inactive 3 days
    at_risk = UserLearningStats.objects.select_related('user').filter(
        user__is_active=True,
        streak__gte=2,
        last_activity_date__in=[yesterday, three_days_ago],
    )

    sent = 0
    for st in at_risk[:100]:
        u = st.user
        if not u.email:
            continue
        is_streak_risk = st.last_activity_date == yesterday
        subject = (
            f'Привет, {u.username}! 5 минут французского в вашем темпе — learn-french.be'
            if is_streak_risk
            else 'Когда будет минутка — заглядывайте на learn-french.be'
        )
        body = (
            f'Bonjour {u.username}!\n\n'
            + (
                f'У вас уже отличная серия — {st.streak} дн. подряд! Если сегодня есть 5 свободных минут, можно легко продлить её одним коротким квизом.\n'
                if is_streak_risk
                else 'Никакой спешки — учиться можно в своём комфортном ритме. Когда появится настроение, вот быстрые ссылки:\n'
            )
            + '\n• Тренажёр глаголов: https://www.learn-french.be/verbs-trainer/\n'
            '• Работа над ошибками: https://www.learn-french.be/review/\n'
            '• Конструктор фраз: https://www.learn-french.be/sentence-builder/\n\n'
            'С теплом,\nКоманда FrenchLessons'
        )
        try:
            send_mail(
                subject=subject,
                message=body,
                from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'no-reply@learn-french.be'),
                recipient_list=[u.email],
                fail_silently=True,
            )
            sent += 1
        except Exception:
            continue

    return JsonResponse({'ok': True, 'checked': at_risk.count(), 'sent': sent})
