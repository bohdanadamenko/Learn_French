from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, UserLearningStats, UserLessonProgress


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """
    Admin configuration for Custom User model.
    """
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff')
    search_fields = ('username', 'email', 'first_name', 'last_name')


@admin.register(UserLearningStats)
class UserLearningStatsAdmin(admin.ModelAdmin):
    list_display = ('user', 'xp', 'streak', 'quizzes_completed', 'last_activity_date')
    search_fields = ('user__username', 'user__email')


@admin.register(UserLessonProgress)
class UserLessonProgressAdmin(admin.ModelAdmin):
    list_display = ('user', 'lesson', 'is_completed', 'best_score', 'total_questions', 'updated_at')
    list_filter = ('is_completed',)
    search_fields = ('user__username', 'lesson__data_lesson_id', 'lesson__title')
