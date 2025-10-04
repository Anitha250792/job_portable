from django.contrib import admin
from django.urls import path
from core import views  # import your app views

urlpatterns = [
    path('admin/', admin.site.urls),           # Django admin
    path('', views.home, name='home'),        # root URL
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('upload_resume/', views.upload_resume, name='upload_resume'),
    path('post_job/', views.post_job, name='post_job'),
    path('apply/<int:job_id>/', views.apply_job, name='apply_job'),
    path('shortlist/<int:app_id>/', views.shortlist, name='shortlist'),
    path('schedule/<int:app_id>/', views.schedule_interview, name='schedule_interview'),
]
