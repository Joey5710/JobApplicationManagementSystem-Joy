from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-company/', views.add_company, name='add_company'),
    path('add-job/', views.add_job, name='add_job'),
    path('view-jobs/', views.view_jobs, name='view_jobs'),
    path('delete-job/<int:job_id>/', views.delete_job, name='delete_job'),
    path('edit-job/<int:job_id>/', views.edit_job, name='edit_job'),
    path('add-application/', views.add_application, name='add_application'),
    path('add-interview/', views.add_interview, name='add_interview'),
    path('view-applications/', views.view_applications, name='view_applications'),
    path('view-interviews/', views.view_interviews, name='view_interviews'),
    path('register-user/', views.register_user, name='register_user'),
    path('view-users/', views.view_users, name='view_users'),
    path('edit-user/<int:user_id>/', views.edit_user, name='edit_user'),
    path('delete-user/<int:user_id>/', views.delete_user, name='delete_user'),
    path('register-account/', views.register_account, name='register_account'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

]