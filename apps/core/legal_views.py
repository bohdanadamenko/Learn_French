"""EU/Belgium GDPR legal pages required for Stripe & commercial launch."""
from django.shortcuts import render


def legal_privacy(request):
    return render(request, 'core/legal_page.html', {'doc_type': 'privacy'})


def legal_terms(request):
    return render(request, 'core/legal_page.html', {'doc_type': 'terms'})


def legal_refund(request):
    return render(request, 'core/legal_page.html', {'doc_type': 'refund'})
