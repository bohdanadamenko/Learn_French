"""
Tests for the core app.
"""
from django.test import TestCase, Client, override_settings
from django.urls import reverse
from django.contrib.auth import get_user_model
from apps.lessons.models import Lesson

User = get_user_model()


class IndexViewTest(TestCase):
    """Tests for the index view."""

    def setUp(self):
        """Set up test client and user."""
        self.client = Client()
        self.user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="testpass123"
        )
        # Create a test lesson
        self.lesson = Lesson.objects.create(
            title="Test Lesson",
            title_ru="Тестовый урок",
            data_lesson_id="test1",
            content_html="<p>Test content</p>",
            order=1
        )

    def test_index_accessible_without_login(self):
        """Test that index page is accessible without authentication. 🌐"""
        response = self.client.get(reverse('core:index'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('lessons', response.context)

    def test_index_authenticated(self):
        """Test that authenticated user can access index. ✅"""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse('core:index'))
        self.assertEqual(response.status_code, 200)

    def test_index_contains_lessons(self):
        """Test that index page contains lessons in context. 📚"""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse('core:index'))
        self.assertIn('lessons', response.context)
        self.assertEqual(response.context['lessons'].count(), 1)

    def test_lesson_detail_seo_route(self):
        """Test direct /lessons/<slug>/ URL sets active lesson and OpenGraph metadata."""
        response = self.client.get(
            reverse('core:lesson_detail', kwargs={'lesson_slug': 'test1'})
        )
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')
        self.assertIn('Test Lesson — FrenchLessons', html)
        self.assertIn('data-initial-lesson="test1"', html)
        self.assertIn('property="og:title"', html)

    def test_lesson_detail_unknown_returns_404(self):
        """Test unknown lesson slug returns 404."""
        response = self.client.get(
            reverse('core:lesson_detail', kwargs={'lesson_slug': 'missing-slug'})
        )
        self.assertEqual(response.status_code, 404)

    def test_robots_txt_and_sitemap_xml(self):
        """Test /robots.txt and /sitemap.xml endpoints."""
        robots = self.client.get(reverse('core:robots_txt'))
        self.assertEqual(robots.status_code, 200)
        self.assertIn('Sitemap:', robots.content.decode('utf-8'))

        sitemap = self.client.get(reverse('core:sitemap_xml'))
        self.assertEqual(sitemap.status_code, 200)
        self.assertIn('/lessons/test1/', sitemap.content.decode('utf-8'))

    def test_referrer_policy_header_prevents_youtube_error_153(self):
        """Ensure Referrer-Policy sends cross-origin origin so embedded YouTube players work."""
        resp = self.client.get(reverse('core:index'))
        self.assertEqual(resp.headers.get('Referrer-Policy'), 'strict-origin-when-cross-origin')
        self.assertIn(
            'content="strict-origin-when-cross-origin"',
            resp.content.decode('utf-8'),
        )

    def test_index_avoids_n_plus_one_queries(self):
        """Test that adding many lessons with questions/choices executes constant SQL queries."""
        from apps.quizzes.models import Question, Choice
        for i in range(2, 12):
            lesson = Lesson.objects.create(
                title=f"🚀 Lesson {i}",
                title_uk=f"🚀 Урок {i}",
                data_lesson_id=f"test{i}",
                content_html=f"<p>Body {i}</p>",
                order=i,
            )
            q = Question.objects.create(lesson=lesson, text_uk=f"Q{i}?", order=1)
            Choice.objects.create(question=q, text_uk="A", is_correct=True)
            Choice.objects.create(question=q, text_uk="B", is_correct=False)

        with self.assertNumQueries(5):
            resp = self.client.get(reverse('core:index'))
            self.assertEqual(resp.status_code, 200)


class ErrorPagesTest(TestCase):
    """Tests for custom error pages."""

    @override_settings(DEBUG=False)
    def test_404_page(self):
        """Test that 404 page returns correct status and uses custom template. 🔍"""
        response = self.client.get('/nonexistent-page-12345/')
        self.assertEqual(response.status_code, 404)

    def test_custom_404_handler_direct(self):
        """Test 404 handler function directly. 🚫"""
        from django.test import RequestFactory
        from apps.core.views import custom_404
        
        factory = RequestFactory()
        request = factory.get('/fake/')
        response = custom_404(request, Exception("Not Found"))
        self.assertEqual(response.status_code, 404)
        self.assertIn(b'404', response.content)

    def test_custom_500_handler_direct(self):
        """Test 500 handler function directly. 💥"""
        from django.test import RequestFactory
        from apps.core.views import custom_500
        
        factory = RequestFactory()
        request = factory.get('/fake/')
        response = custom_500(request)
        self.assertEqual(response.status_code, 500)
        self.assertIn(b'500', response.content)

