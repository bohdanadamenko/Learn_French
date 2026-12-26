from django.urls import path, register_converter
from . import views, growth_views, billing_views, dialogue_views, speech_views


class LangCodeConverter:
    regex = 'uk|ru|en|fr'

    def to_python(self, value):
        return value

    def to_url(self, value):
        return value


register_converter(LangCodeConverter, 'lang')

app_name = 'core'

urlpatterns = [
    path('', views.index, name='index'),
    path('api/lesson/<str:lesson_slug>/', views.lesson_card_fragment, name='lesson_card_fragment'),
    path('<lang:lang_code>/api/lesson/<str:lesson_slug>/', views.lesson_card_fragment, name='lesson_card_fragment_lang'),
    path('api/search/', views.search_lessons_api, name='search_lessons_api'),
    path('<lang:lang_code>/api/search/', views.search_lessons_api, name='search_lessons_api_lang'),
    path('sections/<str:topic_slug>/', views.index, name='section_detail'),
    path('lessons/<str:lesson_slug>/', views.index, name='lesson_detail'),
    path('<lang:lang_code>/', views.index, name='index_lang'),
    path('<lang:lang_code>/sections/<str:topic_slug>/', views.index, name='section_detail_lang'),
    path('<lang:lang_code>/lessons/<str:lesson_slug>/', views.index, name='lesson_detail_lang'),
    path('robots.txt', views.robots_txt, name='robots_txt'),
    path('sitemap.xml', views.sitemap_xml, name='sitemap_xml'),
    path('placement-test/', growth_views.placement_test, name='placement_test'),
    path('delf-mock/<str:level>/', growth_views.delf_mock_exam, name='delf_mock'),
    path('api/delf-mock/complete/', growth_views.delf_mock_complete, name='api_delf_complete'),
    path('for-teachers/', growth_views.for_teachers_landing, name='for_teachers'),
    path('pricing/', growth_views.pricing_page, name='pricing'),
    path('certificate/<str:level>/', growth_views.certificate_view, name='certificate'),
    path('billing/checkout/<str:plan>/', billing_views.create_checkout_session, name='billing_checkout'),
    path('billing/webhook/', billing_views.stripe_webhook, name='stripe_webhook'),
    path('dialogue-trainer/', dialogue_views.dialogue_trainer, name='dialogue_trainer'),
    path('api/dialogue/reply/', dialogue_views.dialogue_reply_api, name='api_dialogue_reply'),
    path('speech-trainer/', speech_views.speech_trainer, name='speech_trainer'),
    path('api/speech/complete/', speech_views.speech_complete_api, name='api_speech_complete'),
]
