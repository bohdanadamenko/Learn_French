from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'users'

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='core:index'), name='logout'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('profile/edit/', views.ProfileUpdateView.as_view(), name='profile_edit'),
    path('become-teacher/', views.BecomeTeacherView.as_view(), name='become_teacher'),
    path('flashcards/', views.FlashcardTrainerView.as_view(), name='flashcards_srs'),
    path('api/flashcards/review/', views.FlashcardReviewAPIView.as_view(), name='api_flashcard_review'),
    path('api/progress/', views.ProgressSyncView.as_view(), name='api_progress'),
]
