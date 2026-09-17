from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("courses/new/", views.course_create, name="course-create"),
    path("courses/<slug:slug>/", views.course_detail, name="course-detail"),
    path("courses/<slug:slug>/enroll/", views.enroll, name="enroll"),
    path("courses/<slug:slug>/materials/new/", views.material_create, name="material-create"),
    path("chat/", views.chat, name="chat"),
    path("chat/<int:session_id>/", views.chat, name="chat-session"),
]
