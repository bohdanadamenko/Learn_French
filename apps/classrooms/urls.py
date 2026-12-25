from django.urls import path
from . import views

app_name = 'classrooms'

urlpatterns = [
    path('', views.ClassroomHubView.as_view(), name='hub'),
    path('create/', views.ClassroomCreateView.as_view(), name='create'),
    path('join/', views.ClassroomJoinByCodeView.as_view(), name='join_code'),
    path('join/<str:invite_code>/', views.ClassroomJoinByLinkView.as_view(), name='join_link'),
    path('<int:pk>/', views.ClassroomDetailView.as_view(), name='detail'),
    path('<int:pk>/student/<int:student_id>/', views.TeacherStudentDetailView.as_view(), name='student_report'),
    path('<int:pk>/assignments/add/', views.ClassroomAddAssignmentView.as_view(), name='add_assignment'),
    path('<int:pk>/assignments/<int:assignment_id>/delete/', views.ClassroomDeleteAssignmentView.as_view(), name='delete_assignment'),
    path('<int:pk>/students/<int:student_id>/remove/', views.ClassroomRemoveStudentView.as_view(), name='remove_student'),
    path('<int:pk>/leave/', views.ClassroomLeaveView.as_view(), name='leave'),
    path('<int:pk>/regenerate-code/', views.ClassroomRegenerateCodeView.as_view(), name='regenerate_code'),
    path('<int:pk>/delete/', views.ClassroomDeleteView.as_view(), name='delete'),
]
