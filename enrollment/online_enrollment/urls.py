from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    
    path('students/', views.students, name="students"),
    path('students/add/', views.add_student, name='add_student'),
    path('students/edit/<int:id>/', views.edit_student, name='edit_student'),

    path('address/', views.address, name="address"),
    path('address/add/', views.add_address, name='add_address'),
    path('address/edit/<int:id>/', views.edit_address, name='edit_address'),

    path('education/', views.education, name="education"),
    path('education/add/', views.add_education, name='add_education'),
    path('education/edit/<int:id>/', views.edit_education, name='edit_education'),

    path('family/', views.family, name="family"),
    path('family/add/', views.add_family, name='add_family'),
    path('family/edit/<int:id>/', views.edit_family, name='edit_family'),

    path('subjects/', views.subjects, name="subjects"),
    path('subject/add/', views.add_subject, name='add_subject'),
    path('subject/edit/<int:id>/', views.edit_subject, name='edit_subject'),

    path('', views.dashboard, name='dashboard'),
]
