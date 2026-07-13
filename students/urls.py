from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),  # Home page
    path("home/", views.home, name="home"),
    path("students/", views.student_list, name="student_list"),
    path("students/add/", views.add_student, name="add_student"),
    path("students/update/<int:id>/", views.update_student, name="update_student"),
    path("students/delete/<int:id>/", views.delete_student, name="delete_student"),
    path("attendance/", views.attendance_list, name="attendance_list"),
    path("attendance/add/", views.add_attendance, name="add_attendance"),
    path("marks/", views.marks_list, name="marks_list"),
    path("marks/add/", views.add_marks, name="add_marks"),
    path("marks/update/<int:id>/", views.update_marks, name="update_marks"),
    path("marks/delete/<int:id>/", views.delete_marks, name="delete_marks"),
    path("marks/result/<int:id>/", views.result_card, name="result_card"),
]