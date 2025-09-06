from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='builder/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('resume/create/', views.resume_create, name='resume_create'),
    path('resume/<int:pk>/edit/', views.resume_edit, name='resume_edit'),
    path('resume/<int:pk>/preview/', views.resume_preview, name='resume_preview'),
    path('resume/<int:pk>/delete/', views.resume_delete, name='resume_delete'),
    path('resume/<int:pk>/download/', views.resume_download_pdf, name='resume_download'),
]