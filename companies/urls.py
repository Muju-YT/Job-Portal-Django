from django.urls import path
from . import views

urlpatterns = [
    path('employer/dashboard/', views.employer_dashboard, name='employer_dashboard'),
    path('employer/post-job/', views.post_job, name='post_job'),
    path('employer/profile/', views.edit_company_profile, name='edit_company_profile'),
    path('employer/job/<int:job_id>/', views.manage_job, name='manage_job'),
    path('employer/job/<int:job_id>/edit/', views.edit_job, name='edit_job'),
    path('employer/job/<int:job_id>/delete/', views.delete_job, name='delete_job'),
    path('employer/application/<int:app_id>/status/<str:status>/', views.update_application_status, name='update_application_status'),
]
