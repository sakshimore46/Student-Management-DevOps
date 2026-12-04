from django.urls import path
from . import views

urlpatterns = [

    # Student URLs
    path('', views.student_list, name='student_list'),
    path('add/', views.student_create, name='student_create'),
    path('edit/<int:id>/', views.student_update, name='student_update'),
    path('delete/<int:id>/', views.student_delete, name='student_delete'),

    # Course URLs
    path('courses/', views.course_list, name='course_list'),
    path('courses/add/', views.course_create, name='course_create'),
    path('courses/edit/<int:id>/', views.course_update, name='course_update'),
    path('courses/delete/<int:id>/', views.course_delete, name='course_delete'),
    
    # Enrollment URLs
    path('enrollments/', views.enrollment_list, name='enrollment_list'),
    path('enrollments/add/', views.enrollment_create, name='enrollment_create'),
    path('enrollments/edit/<int:id>/', views.enrollment_update, name='enrollment_update'),
    path('enrollments/delete/<int:id>/', views.enrollment_delete, name='enrollment_delete'),
    
    # Marks
    path('marks/', views.marks_list, name='marks_list'),
    path('marks/add/', views.marks_create, name='marks_create'),
    path('marks/update/<int:id>/', views.marks_update, name='marks_update'),
    path('marks/delete/<int:id>/', views.marks_delete, name='marks_delete'),
    
    # Attendes
    path('attendance/', views.attendance_list, name='attendance_list'),
    path('attendance/add/', views.attendance_create, name='attendance_create'),
    path('attendance/update/<int:id>/', views.attendance_update, name='attendance_update'),
    path('attendance/delete/<int:id>/', views.attendance_delete, name='attendance_delete'),
    
    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Authentication urls
    path('login/', views.user_login, name='user_login'),
    path('logout/', views.user_logout, name='user_logout'),

]