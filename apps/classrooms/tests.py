import json
from datetime import date, timedelta
from django.contrib.auth import get_user_model
from django.core import mail
from django.test import Client, TestCase
from django.urls import reverse

from apps.lessons.models import Lesson, Topic
from apps.users.models import UserFlashcardSRS, UserLearningStats, UserLessonProgress
from .models import (
    Classroom,
    ClassroomAssignment,
    ClassroomMembership,
    CustomClassroomLesson,
    CustomLessonSubmission,
)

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

    def test_custom_teacher_lesson_submission_and_review(self):
        classroom = Classroom.objects.create(teacher=self.teacher, name='Writing A2')
        ClassroomMembership.objects.create(classroom=classroom, student=self.student)

        # Teacher creates a custom lesson
        self.client.force_login(self.teacher)
        resp = self.client.post(
            reverse('classrooms:custom_lesson_add', kwargs={'pk': classroom.pk}),
            {'title': 'Сочинение: Мой день', 'content': 'Напишите 5 предложений о вашем дне.'},
        )
        self.assertEqual(resp.status_code, 302)
        cl = CustomClassroomLesson.objects.get(classroom=classroom, title='Сочинение: Мой день')

        # Student reads & submits answer
        self.client.force_login(self.student)
        detail_url = reverse('classrooms:custom_lesson_detail', kwargs={'pk': classroom.pk, 'custom_id': cl.pk})
        self.assertEqual(self.client.get(detail_url).status_code, 200)
        self.assertEqual(
            self.client.post(detail_url, {'answer_text': 'Je me lève à 7h et je prends un café.'}).status_code,
            302,
        )
        sub = CustomLessonSubmission.objects.get(custom_lesson=cl, student=self.student)

        # Teacher reviews and grades submission
        self.client.force_login(self.teacher)
        review_url = reverse(
            'classrooms:custom_lesson_review',
            kwargs={'pk': classroom.pk, 'custom_id': cl.pk, 'submission_id': sub.pk},
        )
        self.assertEqual(
            self.client.post(review_url, {'grade': '10/10', 'teacher_feedback': 'Très bien !'}).status_code,
            302,
        )
        sub.refresh_from_db()
        self.assertEqual(sub.grade, '10/10')
        self.assertEqual(sub.teacher_feedback, 'Très bien !')
        self.assertIsNotNone(sub.reviewed_at)

    def test_srs_flashcard_trainer_and_sm2_review(self):
        self.lesson.content_html = (
            '<div class="flip-card"><div class="flip-card-inner">'
            '<div class="flip-card-front"><strong>Привет</strong></div>'
            '<div class="flip-card-back"><strong>Bonjour</strong><span>[бонжур]</span></div>'
            '</div></div>'
        )
        self.lesson.content_html_uk = self.lesson.content_html
        self.lesson.save()

        self.client.force_login(self.student)
        resp = self.client.get(reverse('users:flashcards_srs'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Bonjour')

        # Submit an 'easy' review
        review_resp = self.client.post(
            reverse('users:api_flashcard_review'),
            data=json.dumps({
                'lesson_id': self.lesson.data_lesson_id,
                'card_key': 'test-key-bonjour',
                'front_text': 'Привет',
                'back_fr': 'Bonjour',
                'back_note': '[бонжур]',
                'rating': 'easy',
            }),
            content_type='application/json',
        )
        self.assertEqual(review_resp.status_code, 200)
        payload = review_resp.json()
        self.assertTrue(payload['ok'])
        self.assertEqual(payload['interval_days'], 4)
        self.assertEqual(payload['xp'], 5)
        self.assertEqual(UserFlashcardSRS.objects.filter(user=self.student).count(), 1)

    def test_email_notifications_for_homework_custom_lesson_and_review(self):
        self.student.email = 'student@example.com'
        self.student.save(update_fields=['email'])
        classroom = Classroom.objects.create(teacher=self.teacher, name='Email Class')
        ClassroomMembership.objects.create(classroom=classroom, student=self.student)

        mail.outbox.clear()
        self.client.force_login(self.teacher)

        # 1. Assign standard homework -> sends email
        self.assertEqual(
            self.client.post(
                reverse('classrooms:add_assignment', kwargs={'pk': classroom.pk}),
                {'lesson': self.lesson.pk, 'note': 'Repeat aloud'},
            ).status_code,
            302,
        )
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('student@example.com', mail.outbox[0].to)
        self.assertIn('Email Class', mail.outbox[0].subject)

        # 2. Publish custom lesson -> sends email
        self.assertEqual(
            self.client.post(
                reverse('classrooms:custom_lesson_add', kwargs={'pk': classroom.pk}),
                {'title': 'Dictée 1', 'content': 'Write 3 sentences.'},
            ).status_code,
            302,
        )
        self.assertEqual(len(mail.outbox), 2)
        self.assertIn('Dictée 1', mail.outbox[1].subject)

        cl = CustomClassroomLesson.objects.get(classroom=classroom, title='Dictée 1')
        sub = CustomLessonSubmission.objects.create(
            custom_lesson=cl, student=self.student, answer_text='Bonjour Bruxelles.'
        )

        # 3. Review submission -> sends email
        self.assertEqual(
            self.client.post(
                reverse(
                    'classrooms:custom_lesson_review',
                    kwargs={'pk': classroom.pk, 'custom_id': cl.pk, 'submission_id': sub.pk},
                ),
                {'grade': '9/10', 'teacher_feedback': 'Bravo!'},
            ).status_code,
            302,
        )
        self.assertEqual(len(mail.outbox), 3)
        self.assertIn('9/10', mail.outbox[2].body)
        self.assertIn('Bravo!', mail.outbox[2].body)

    def test_speech_trainer_page_and_xp_api(self):
        # Guest access to A1
        resp = self.client.get(reverse('core:speech_trainer'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'sp-phrases-data')

        # Authenticated XP award
        self.client.force_login(self.student)
        api_resp = self.client.post(
            reverse('core:api_speech_complete'),
            data=json.dumps({'score': 8, 'total': 10, 'mode': 'listening'}),
            content_type='application/json',
        )
        self.assertEqual(api_resp.status_code, 200)
        data = api_resp.json()
        self.assertTrue(data['ok'])
        self.assertTrue(data['authenticated'])
        self.assertEqual(data['xp_gained'], 15)
        self.assertGreaterEqual(data['xp'], 15)

    def test_seo_guides_pwa_and_free_vs_pro_limits(self):
        # SEO guides + JSON-LD
        for name in ('core:seo_belgian_french', 'core:seo_delf_prep', 'core:seo_french_belgium'):
            r = self.client.get(reverse(name))
            self.assertEqual(r.status_code, 200)
            self.assertContains(r, 'application/ld+json')

        # PWA manifest & service worker
        mf = self.client.get(reverse('core:manifest_json'))
        self.assertEqual(mf.status_code, 200)
        self.assertIn('FrenchLessons', mf.content.decode('utf-8'))
        sw = self.client.get(reverse('core:service_worker_js'))
        self.assertEqual(sw.status_code, 200)
        self.assertIn('CACHE_NAME', sw.content.decode('utf-8'))

        # Free teacher limit: 1 classroom max; 2nd redirects to pricing
        self.client.force_login(self.teacher)
        r1 = self.client.post(reverse('classrooms:create'), {'name': 'Free Class 1', 'level': 'A1'})
        self.assertEqual(r1.status_code, 302)
        self.assertEqual(Classroom.objects.filter(teacher=self.teacher).count(), 1)

        r2 = self.client.post(reverse('classrooms:create'), {'name': 'Free Class 2', 'level': 'A2'})
        self.assertRedirects(r2, reverse('core:pricing'))
        self.assertEqual(Classroom.objects.filter(teacher=self.teacher).count(), 1)

        # Upgrade teacher to Teacher Pro -> 2nd classroom allowed
        self.teacher.plan = User.Plan.TEACHER_PRO
        self.teacher.save(update_fields=['plan'])
        r3 = self.client.post(reverse('classrooms:create'), {'name': 'Pro Class 2', 'level': 'B1'})
        self.assertEqual(r3.status_code, 302)
        self.assertEqual(Classroom.objects.filter(teacher=self.teacher).count(), 2)

    def test_dialogue_grammar_correction_and_verbs_trainer(self):
        # Dialogue rule-based grammar correction catches "je suis 25 ans"
        dlg = self.client.post(
            reverse('core:api_dialogue_reply'),
            data=json.dumps({'scenario_id': 'boulangerie', 'message': 'Bonjour, je suis 25 ans', 'turn': 0}),
            content_type='application/json',
        )
        self.assertEqual(dlg.status_code, 200)
        d_data = dlg.json()
        self.assertTrue(d_data['ok'])
        self.assertIn("J'ai 25 ans", d_data['correction'])
        self.assertTrue(bool(d_data['explanation']))

        # Verbs trainer page + XP API
        vr = self.client.get(reverse('core:verbs_trainer') + '?tense=present')
        self.assertEqual(vr.status_code, 200)
        self.assertContains(vr, 'vb-drill-data')

        self.client.force_login(self.student)
        v_api = self.client.post(
            reverse('core:api_verbs_complete'),
            data=json.dumps({'score': 9, 'total': 10}),
            content_type='application/json',
        )
        self.assertEqual(v_api.status_code, 200)
        self.assertEqual(v_api.json()['xp_gained'], 15)
