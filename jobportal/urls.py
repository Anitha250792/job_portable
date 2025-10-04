from django.contrib import admin
from django.urls import path
from core import views
from django.contrib.auth import views as auth_views  # import auth views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),  # <-- add this
    path('dashboard/', views.dashboard, name='dashboard'),
    path('upload_resume/', views.upload_resume, name='upload_resume'),
    path('post_job/', views.post_job, name='post_job'),
    path('apply/<int:job_id>/', views.apply_job, name='apply_job'),
    path('shortlist/<int:app_id>/', views.shortlist, name='shortlist'),
    path('schedule/<int:app_id>/', views.schedule_interview, name='schedule_interview'),
]
