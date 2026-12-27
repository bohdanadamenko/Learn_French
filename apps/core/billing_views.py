"""Zero-dependency Stripe Checkout & Webhook integration (uses Python stdlib urllib + HMAC)."""
import hashlib
import hmac
import json
import urllib.error
import urllib.parse
import urllib.request

from decouple import config
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

User = get_user_model()


@login_required(login_url='users:login')
@require_POST
def create_checkout_session(request, plan):
    """Create a Stripe Checkout subscription session for student_pro or teacher_pro."""
    if plan not in ('student_pro', 'teacher_pro'):
        return redirect('core:pricing')

    secret_key = config('STRIPE_SECRET_KEY', default='').strip()
    cycle = (request.POST.get('cycle') or 'month').strip().lower()
    if plan == 'student_pro':
        price_id = (
            config('STRIPE_PRICE_STUDENT_PRO_YEAR', default='').strip()
            if cycle == 'year' else ''
        ) or config('STRIPE_PRICE_STUDENT_PRO', default='').strip()
    else:
        price_id = (
            config('STRIPE_PRICE_TEACHER_PRO_YEAR', default='').strip()
            if cycle == 'year' else ''
        ) or config('STRIPE_PRICE_TEACHER_PRO', default='').strip()

    if not secret_key or not price_id:
        messages.info(
            request,
            _('Онлайн-оплата Stripe ещё не активирована администратором. Сейчас все функции открыты для тестирования!'),
        )
        return redirect('core:pricing')

    success_url = request.build_absolute_uri(reverse('users:profile')) + '?upgraded=1'
    cancel_url = request.build_absolute_uri(reverse('core:pricing'))

    form_data = urllib.parse.urlencode({
        'mode': 'subscription',
        'line_items[0][price]': price_id,
        'line_items[0][quantity]': '1',
        'allow_promotion_codes': 'true',
        'subscription_data[trial_period_days]': '7',
        'customer_email': request.user.email,
        'client_reference_id': str(request.user.id),
        'metadata[user_id]': str(request.user.id),
        'metadata[plan]': plan,
        'metadata[cycle]': cycle,
        'success_url': success_url,
        'cancel_url': cancel_url,
    }).encode('utf-8')

    req = urllib.request.Request(
        'https://api.stripe.com/v1/checkout/sessions',
        data=form_data,
        headers={
            'Authorization': f'Bearer {secret_key}',
            'Content-Type': 'application/x-www-form-urlencoded',
        },
        method='POST',
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            session = json.loads(resp.read().decode('utf-8'))
            checkout_url = session.get('url')
            if checkout_url:
                return redirect(checkout_url)
    except (urllib.error.URLError, ValueError) as exc:
        messages.error(request, _('Не удалось создать сессию оплаты Stripe: %(err)s') % {'err': str(exc)})

    return redirect('core:pricing')


def _verify_stripe_signature(payload_bytes: bytes, sig_header: str, secret: str) -> bool:
    if not sig_header or not secret:
        return False
    parts = dict(item.split('=', 1) for item in sig_header.split(',') if '=' in item)
    timestamp = parts.get('t')
    signature = parts.get('v1')
    if not timestamp or not signature:
        return False
    signed_payload = f"{timestamp}.".encode('utf-8') + payload_bytes
    expected = hmac.new(secret.encode('utf-8'), signed_payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)


@csrf_exempt
@require_POST
def stripe_webhook(request):
    """Handle Stripe subscription lifecycle webhooks to auto-activate/deactivate Pro plans."""
    webhook_secret = config('STRIPE_WEBHOOK_SECRET', default='').strip()
    raw_body = request.body

    if webhook_secret:
        sig = request.META.get('HTTP_STRIPE_SIGNATURE', '')
        if not _verify_stripe_signature(raw_body, sig, webhook_secret):
            return HttpResponseBadRequest('Invalid signature')

    try:
        event = json.loads(raw_body.decode('utf-8'))
    except (ValueError, UnicodeDecodeError):
        return HttpResponseBadRequest('Invalid JSON')

    event_type = event.get('type')
    data_obj = event.get('data', {}).get('object', {})

    if event_type == 'checkout.session.completed':
        metadata = data_obj.get('metadata') or {}
        user_id = metadata.get('user_id') or data_obj.get('client_reference_id')
        plan = metadata.get('plan', 'student_pro')
        customer_id = data_obj.get('customer') or ''
        if user_id and plan in ('student_pro', 'teacher_pro'):
            user = User.objects.filter(pk=user_id).first()
            if user:
                user.plan = plan
                if customer_id:
                    user.stripe_customer_id = customer_id
                if plan == 'teacher_pro' and user.role != User.Role.TEACHER:
                    user.role = User.Role.TEACHER
                user.save(update_fields=['plan', 'stripe_customer_id', 'role'])

    elif event_type == 'customer.subscription.deleted':
        customer_id = data_obj.get('customer')
        if customer_id:
            User.objects.filter(stripe_customer_id=customer_id).update(plan=User.Plan.FREE)

    return HttpResponse(status=200)


@login_required(login_url='users:login')
@require_POST
def create_billing_portal_session(request):
    """Redirect subscribed users to Stripe Customer Portal to manage or cancel their plan."""
    secret_key = config('STRIPE_SECRET_KEY', default='').strip()
    customer_id = (getattr(request.user, 'stripe_customer_id', '') or '').strip()

    if not secret_key or not customer_id:
        messages.info(request, _('У вас пока нет активной подписки Stripe для управления.'))
        return redirect('core:pricing')

    return_url = request.build_absolute_uri(reverse('users:profile'))
    form_data = urllib.parse.urlencode({
        'customer': customer_id,
        'return_url': return_url,
    }).encode('utf-8')

    req = urllib.request.Request(
        'https://api.stripe.com/v1/billing_portal/sessions',
        data=form_data,
        headers={
            'Authorization': f'Bearer {secret_key}',
            'Content-Type': 'application/x-www-form-urlencoded',
        },
        method='POST',
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            session = json.loads(resp.read().decode('utf-8'))
            portal_url = session.get('url')
            if portal_url:
                return redirect(portal_url)
    except (urllib.error.URLError, ValueError) as exc:
        messages.error(request, _('Не удалось открыть портал управления подпиской: %(err)s') % {'err': str(exc)})

    return redirect('users:profile')
