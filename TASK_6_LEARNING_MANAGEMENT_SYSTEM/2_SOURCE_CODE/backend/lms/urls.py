from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("courses/", views.course_list, name="course_list"),
    path("courses/<int:pk>/", views.course_detail, name="course_detail"),
    path("courses/<int:pk>/enroll/", views.enroll_course, name="enroll_course"),
    path("lessons/<int:lesson_id>/toggle/", views.toggle_lesson_complete, name="toggle_lesson_complete"),
    path("lessons/<int:lesson_id>/material/", views.download_material, name="download_material"),
    # Auth
    path("register/", views.user_register, name="register"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    # Student
    path("student/", views.student_dashboard, name="student_dashboard"),
    path("assignments/<int:assignment_id>/submit/", views.submit_assignment, name="submit_assignment"),
    path("quizzes/<int:quiz_id>/take/", views.take_quiz, name="take_quiz"),
    path("quiz-attempts/<int:attempt_id>/result/", views.quiz_result, name="quiz_result"),
    # Instructor
    path("instructor/", views.instructor_dashboard, name="instructor_dashboard"),
    path("instructor/courses/new/", views.instructor_course_create, name="instructor_course_create"),
    path("instructor/courses/<int:pk>/manage/", views.instructor_course_manage, name="instructor_course_manage"),
    path("instructor/courses/<int:pk>/edit/", views.instructor_course_edit, name="instructor_course_edit"),
    path("instructor/courses/<int:pk>/delete/", views.instructor_course_delete, name="instructor_course_delete"),
    path("instructor/courses/<int:course_pk>/lessons/add/", views.instructor_add_lesson, name="instructor_add_lesson"),
    path("instructor/courses/<int:course_pk>/assignments/add/", views.instructor_add_assignment, name="instructor_add_assignment"),
    path("instructor/courses/<int:course_pk>/quizzes/add/", views.instructor_add_quiz, name="instructor_add_quiz"),
    path("instructor/quizzes/<int:quiz_id>/", views.instructor_manage_quiz, name="instructor_manage_quiz"),
    path("instructor/assignments/<int:assignment_id>/submissions/", views.instructor_submissions, name="instructor_submissions"),
    path("instructor/submissions/<int:submission_id>/evaluate/", views.instructor_evaluate, name="instructor_evaluate"),
    # Admin
    path("lms-admin/", views.admin_dashboard, name="admin_dashboard"),
]
