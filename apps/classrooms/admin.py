from django.contrib import admin
from .models import (
    Classroom,
    ClassroomMembership,
    ClassroomAssignment,
    CustomClassroomLesson,
    CustomLessonSubmission,
)


@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('name', 'teacher', 'level', 'invite_code', 'is_active', 'created_at')
    list_filter = ('level', 'is_active')
    search_fields = ('name', 'invite_code', 'teacher__username', 'teacher__email')
    readonly_fields = ('invite_code', 'created_at')


@admin.register(ClassroomMembership)
class ClassroomMembershipAdmin(admin.ModelAdmin):
    list_display = ('classroom', 'student', 'joined_at')
    list_filter = ('classroom',)
    search_fields = ('classroom__name', 'student__username', 'student__email')


@admin.register(ClassroomAssignment)
class ClassroomAssignmentAdmin(admin.ModelAdmin):
    list_display = ('classroom', 'lesson', 'due_date', 'created_at')
    list_filter = ('classroom', 'due_date')
    search_fields = ('classroom__name', 'lesson__title', 'note')


@admin.register(CustomClassroomLesson)
class CustomClassroomLessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'classroom', 'due_date', 'created_at')
    list_filter = ('classroom', 'due_date')
    search_fields = ('title', 'content', 'classroom__name')


@admin.register(CustomLessonSubmission)
class CustomLessonSubmissionAdmin(admin.ModelAdmin):
    list_display = ('custom_lesson', 'student', 'grade', 'submitted_at', 'reviewed_at')
    list_filter = ('custom_lesson__classroom',)
    search_fields = ('student__username', 'custom_lesson__title', 'answer_text')
