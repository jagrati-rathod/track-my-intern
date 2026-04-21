from django.urls import path
from . import views

app_name = 'applications'

urlpatterns = [
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('recruiter/dashboard/', views.recruiter_dashboard_view, name='recruiter_dashboard'),
    path('apply/<int:job_id>/', views.apply_job_view, name='apply'),
    path('update-status/<int:app_id>/', views.update_status_view, name='update_status'),
]
