from datetime import date, timedelta
from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from apps.lessons.models import Lesson, Topic
from apps.users.models import UserLearningStats, UserLessonProgress
from .models import Classroom, ClassroomAssignment, ClassroomMembership

User = get_user_model()


class ClassroomFlowTests(TestCase):
    def setUp(self):
        self.topic = Topic.objects.create(title='Basics', emoji='🚀', order=1)
        self.lesson = Lesson.objects.create(
            topic=self.topic,
            title='Урок 1: Артикли',
            data_lesson_id='lesson-test-articles',
            content_html='<p>Test content</p>',
            order=1,
        )
        self.teacher = User.objects.create_user(
            username='prof_marie',
            email='marie@example.com',
            password='Password123!',
            role=User.Role.TEACHER,
        )
        self.student = User.objects.create_user(
            username='eleve_paul',
            email='paul@example.com',
            password='Password123!',
            role=User.Role.STUDENT,
        )
        self.outsider = User.objects.create_user(
            username='other_user',
            email='other@example.com',
            password='Password123!',
            role=User.Role.STUDENT,
        )
        self.client = Client(HTTP_HOST='localhost')

    def test_student_can_become_teacher(self):
        self.assertFalse(self.student.is_teacher)
        self.client.force_login(self.student)
        resp = self.client.post(reverse('users:become_teacher'))
        self.assertEqual(resp.status_code, 302)
        self.student.refresh_from_db()
        self.assertTrue(self.student.is_teacher)

    def test_full_teacher_class_homework_and_monitoring_flow(self):
        # 1. Teacher creates a classroom
        self.client.force_login(self.teacher)
        resp = self.client.post(reverse('classrooms:create'), {
            'name': 'Группа A1 Вечер',
            'level': Classroom.Level.A1,
            'description': 'Вторник и четверг в 19:00',
        })
        self.assertEqual(resp.status_code, 302)
        classroom = Classroom.objects.get(name='Группа A1 Вечер')
        self.assertTrue(classroom.invite_code.startswith('FR-'))

        # 2. Teacher assigns homework
        due = date.today() + timedelta(days=5)
        resp = self.client.post(
            reverse('classrooms:add_assignment', kwargs={'pk': classroom.pk}),
            {'lesson': self.lesson.id, 'due_date': due.isoformat(), 'note': 'Пройти квиз'},
        )
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(ClassroomAssignment.objects.filter(classroom=classroom).count(), 1)

        # 3. Student joins by invite code
        self.client.force_login(self.student)
        resp = self.client.post(
            reverse('classrooms:join_code'),
            {'invite_code': classroom.invite_code.lower()},
        )
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(
            ClassroomMembership.objects.filter(classroom=classroom, student=self.student).exists()
        )

        # Student sees homework on hub and classroom detail
        hub_resp = self.client.get(reverse('classrooms:hub'))
        self.assertEqual(hub_resp.status_code, 200)
        self.assertContains(hub_resp, 'Урок 1: Артикли')

        detail_resp = self.client.get(reverse('classrooms:detail', kwargs={'pk': classroom.pk}))
        self.assertEqual(detail_resp.status_code, 200)
        self.assertContains(detail_resp, 'Пройти квиз')

        # 4. Student completes lesson + quiz
        stats, _ = UserLearningStats.objects.get_or_create(user=self.student)
        stats.record_activity(xp_gain=45, quiz_completed=True)
        UserLessonProgress.objects.create(
            user=self.student,
            lesson=self.lesson,
            is_completed=True,
            best_score=4,
            total_questions=4,
        )

        # 5. Teacher views class dashboard & student detail report
        self.client.force_login(self.teacher)
        t_resp = self.client.get(reverse('classrooms:detail', kwargs={'pk': classroom.pk}))
        self.assertEqual(t_resp.status_code, 200)
        self.assertContains(t_resp, 'eleve_paul')
        self.assertContains(t_resp, '100%')

        rep_resp = self.client.get(
            reverse('classrooms:student_report', kwargs={'pk': classroom.pk, 'student_id': self.student.id})
        )
        self.assertEqual(rep_resp.status_code, 200)
        self.assertContains(rep_resp, '4/4')

    def test_access_controls_enforced(self):
        classroom = Classroom.objects.create(teacher=self.teacher, name='Private A2')
        ClassroomMembership.objects.create(classroom=classroom, student=self.student)

        # Outsider cannot view classroom
        self.client.force_login(self.outsider)
        self.assertEqual(
            self.client.get(reverse('classrooms:detail', kwargs={'pk': classroom.pk})).status_code,
            404,
        )

        # Student cannot view teacher student report or regenerate code or delete class
        self.client.force_login(self.student)
        self.assertEqual(
            self.client.get(
                reverse('classrooms:student_report', kwargs={'pk': classroom.pk, 'student_id': self.student.id})
            ).status_code,
            404,
        )
        self.assertEqual(
            self.client.post(reverse('classrooms:regenerate_code', kwargs={'pk': classroom.pk})).status_code,
            404,
        )
        self.assertEqual(
            self.client.post(reverse('classrooms:delete', kwargs={'pk': classroom.pk})).status_code,
            404,
        )

    def test_join_via_shareable_link_and_leave(self):
        classroom = Classroom.objects.create(teacher=self.teacher, name='Link Class')
        self.client.force_login(self.student)

        # GET confirmation page
        url = reverse('classrooms:join_link', kwargs={'invite_code': classroom.invite_code})
        self.assertEqual(self.client.get(url).status_code, 200)

        # POST joins classroom
        self.assertEqual(self.client.post(url).status_code, 302)
        self.assertTrue(
            ClassroomMembership.objects.filter(classroom=classroom, student=self.student).exists()
        )

        # Student can leave classroom
        self.assertEqual(
            self.client.post(reverse('classrooms:leave', kwargs={'pk': classroom.pk})).status_code,
            302,
        )
        self.assertFalse(
            ClassroomMembership.objects.filter(classroom=classroom, student=self.student).exists()
        )
