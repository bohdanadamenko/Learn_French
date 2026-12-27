"""Smart Mistakes & Spaced Review trainer (/review/)."""
from django.shortcuts import render


def review_trainer(request):
    return render(request, 'core/review_trainer.html', {})
