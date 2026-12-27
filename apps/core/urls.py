from django.urls import path, register_converter
from . import views, growth_views, billing_views, dialogue_views, speech_views, seo_views, verbs_views, review_views, legal_views, sentence_views, retention_views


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
    path('manifest.json', views.manifest_json, name='manifest_json'),
    path('sw.js', views.service_worker_js, name='service_worker_js'),
    path('placement-test/', growth_views.placement_test, name='placement_test'),
    path('delf-mock/<str:level>/', growth_views.delf_mock_exam, name='delf_mock'),
    path('api/delf-mock/complete/', growth_views.delf_mock_complete, name='api_delf_complete'),
    path('for-teachers/', growth_views.for_teachers_landing, name='for_teachers'),
    path('pricing/', growth_views.pricing_page, name='pricing'),
    path('certificate/<str:level>/', growth_views.certificate_view, name='certificate'),
    path('billing/checkout/<str:plan>/', billing_views.create_checkout_session, name='billing_checkout'),
    path('billing/portal/', billing_views.create_billing_portal_session, name='billing_portal'),
    path('billing/webhook/', billing_views.stripe_webhook, name='stripe_webhook'),
    path('dialogue-trainer/', dialogue_views.dialogue_trainer, name='dialogue_trainer'),
    path('api/dialogue/reply/', dialogue_views.dialogue_reply_api, name='api_dialogue_reply'),
    path('speech-trainer/', speech_views.speech_trainer, name='speech_trainer'),
    path('api/speech/complete/', speech_views.speech_complete_api, name='api_speech_complete'),
    path('verbs-trainer/', verbs_views.verbs_trainer, name='verbs_trainer'),
    path('api/verbs/complete/', verbs_views.verbs_complete_api, name='api_verbs_complete'),
    path('review/', review_views.review_trainer, name='review_trainer'),
    path('sentence-builder/', sentence_views.sentence_builder, name='sentence_builder'),
    path('api/sentence/complete/', sentence_views.sentence_complete_api, name='api_sentence_complete'),
    path('api/cron/retention/', retention_views.retention_cron_view, name='api_cron_retention'),
    path('legal/privacy/', legal_views.legal_privacy, name='legal_privacy'),
    path('legal/terms/', legal_views.legal_terms, name='legal_terms'),
    path('legal/refund/', legal_views.legal_refund, name='legal_refund'),
    path('guides/belgian-french/', seo_views.seo_belgian_french, name='seo_belgian_french'),
    path('guides/delf-a1-a2/', seo_views.seo_delf_prep, name='seo_delf_prep'),
    path('guides/french-for-belgium/', seo_views.seo_french_belgium, name='seo_french_belgium'),
]
