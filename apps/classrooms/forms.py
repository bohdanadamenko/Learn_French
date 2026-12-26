from django import forms
from django.utils.translation import gettext_lazy as _
from apps.lessons.models import Lesson
from .models import Classroom, ClassroomAssignment, CustomClassroomLesson, CustomLessonSubmission


class CustomClassroomLessonForm(forms.ModelForm):
    class Meta:
        model = CustomClassroomLesson
        fields = ('title', 'due_date', 'content')
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'cr-input',
                'placeholder': _('Напр., Сочинение: Мой день в Брюсселе'),
            }),
            'due_date': forms.DateInput(attrs={'class': 'cr-input', 'type': 'date'}),
            'content': forms.Textarea(attrs={
                'class': 'cr-input',
                'rows': 5,
                'placeholder': _('Напишите теорию, упражнения или вопросы для учеников...'),
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['due_date'].required = False


class CustomLessonSubmissionForm(forms.ModelForm):
    class Meta:
        model = CustomLessonSubmission
        fields = ('answer_text',)
        widgets = {
            'answer_text': forms.Textarea(attrs={
                'class': 'cr-input',
                'rows': 5,
                'placeholder': _('Напишите ваш ответ на французском здесь...'),
            }),
        }


class SubmissionReviewForm(forms.ModelForm):
    class Meta:
        model = CustomLessonSubmission
        fields = ('grade', 'teacher_feedback')
        widgets = {
            'grade': forms.TextInput(attrs={
                'class': 'cr-input',
                'placeholder': _('Напр., 10/10 или Отлично'),
            }),
            'teacher_feedback': forms.Textarea(attrs={
                'class': 'cr-input',
                'rows': 2,
                'placeholder': _('Комментарий и разбор ошибок...'),
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['grade'].required = False
        self.fields['teacher_feedback'].required = False


class ClassroomCreateForm(forms.ModelForm):
    class Meta:
        model = Classroom
        fields = ('name', 'level', 'description')
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'cr-input',
                'placeholder': _('Напр., Группа A1 — Вторник/Четверг'),
            }),
            'level': forms.Select(attrs={'class': 'cr-input'}),
            'description': forms.Textarea(attrs={
                'class': 'cr-input',
                'rows': 3,
                'placeholder': _('Расписание, цели курса или заметка для учеников (необязательно)'),
            }),
        }


class JoinClassroomForm(forms.Form):
    invite_code = forms.CharField(
        max_length=16,
        label=_('Код класса'),
        widget=forms.TextInput(attrs={
            'class': 'cr-input',
            'placeholder': 'FR-7K2M',
            'autocomplete': 'off',
            'style': 'text-transform: uppercase; letter-spacing: 0.08em; font-weight: 700;',
        }),
    )

    def clean_invite_code(self):
        return (self.cleaned_data.get('invite_code') or '').strip().upper()


class ClassroomAssignmentForm(forms.ModelForm):
    class Meta:
        model = ClassroomAssignment
        fields = ('lesson', 'due_date', 'note')
        widgets = {
            'lesson': forms.Select(attrs={'class': 'cr-input'}),
            'due_date': forms.DateInput(attrs={'class': 'cr-input', 'type': 'date'}),
            'note': forms.TextInput(attrs={
                'class': 'cr-input',
                'placeholder': _('Напр., Выучить карточки и пройти тест на 4/4'),
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['lesson'].queryset = Lesson.objects.select_related('topic').order_by('order', 'id')
        self.fields['due_date'].required = False
        self.fields['note'].required = False
