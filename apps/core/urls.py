from django.urls import path, register_converter
from . import views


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
    path('sections/<str:topic_slug>/', views.index, name='section_detail'),
    path('lessons/<str:lesson_slug>/', views.index, name='lesson_detail'),
    path('<lang:lang_code>/', views.index, name='index_lang'),
    path('<lang:lang_code>/sections/<str:topic_slug>/', views.index, name='section_detail_lang'),
    path('<lang:lang_code>/lessons/<str:lesson_slug>/', views.index, name='lesson_detail_lang'),
    path('robots.txt', views.robots_txt, name='robots_txt'),
    path('sitemap.xml', views.sitemap_xml, name='sitemap_xml'),
]
