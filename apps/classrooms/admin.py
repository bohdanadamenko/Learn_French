from django.contrib import admin
from .models import Classroom, ClassroomMembership, ClassroomAssignment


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
