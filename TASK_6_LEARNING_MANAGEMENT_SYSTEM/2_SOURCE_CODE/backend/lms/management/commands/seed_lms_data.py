"""Idempotent seeder for Task 6 — Learning Management System."""
from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from backend.lms.models import (
    Assignment,
    Course,
    Enrollment,
    Lesson,
    LessonProgress,
    Question,
    Quiz,
    QuizAttempt,
    UserProfile,
)


class Command(BaseCommand):
    help = "Seeds Admin, Instructor, Student accounts, courses, lessons, assignments, and MCQ quiz."

    def handle(self, *args, **options):
        User = get_user_model()
        admin, _ = User.objects.get_or_create(username="admin", defaults={"email": "admin@learnflow.edu", "is_staff": True, "is_superuser": True, "first_name": "LMS", "last_name": "Admin"})
        admin.set_password("Admin@2026!LMS")
        admin.is_staff = True
        admin.is_superuser = True
        admin.save()
        UserProfile.objects.update_or_create(user=admin, defaults={"role": UserProfile.Role.ADMIN})

        instructor, _ = User.objects.get_or_create(username="instructor", defaults={"email": "mentor@learnflow.edu", "first_name": "Dr. Vikram", "last_name": "Rao"})
        instructor.set_password("Inst@2026!LMS")
        instructor.save()
        UserProfile.objects.update_or_create(user=instructor, defaults={"role": UserProfile.Role.INSTRUCTOR, "bio": "Senior Python & Full Stack Engineer"})

        student, _ = User.objects.get_or_create(username="student", defaults={"email": "student@learnflow.edu", "first_name": "Nithya", "last_name": "Selvam"})
        student.set_password("Stud@2026!LMS")
        student.save()
        UserProfile.objects.update_or_create(user=student, defaults={"role": UserProfile.Role.STUDENT})

        c1, _ = Course.objects.get_or_create(
            title="Full Stack Web Development with Django & MySQL",
            instructor=instructor,
            defaults={
                "category": "Web Development",
                "duration": "6 Weeks",
                "level": Course.Level.BEGINNER,
                "status": Course.Status.PUBLISHED,
                "description": "Master HTML5, CSS3, Bootstrap 5, Python, Django ORM, and MySQL database design by building real-world projects.",
            },
        )
        c2, _ = Course.objects.get_or_create(
            title="SQL & Relational Database Mastery",
            instructor=instructor,
            defaults={
                "category": "Databases",
                "duration": "4 Weeks",
                "level": Course.Level.INTERMEDIATE,
                "status": Course.Status.PUBLISHED,
                "description": "Learn normalization, joins, indexes, transactions, and performance tuning in MySQL 8.",
            },
        )

        l1, _ = Lesson.objects.get_or_create(course=c1, order=1, defaults={"title": "Introduction to Django MVT Architecture", "content": "Django follows the Model-View-Template (MVT) pattern separating database logic, request handling, and HTML presentation cleanly."})
        l2, _ = Lesson.objects.get_or_create(course=c1, order=2, defaults={"title": "Connecting Django to MySQL 8", "content": "Configure DATABASES in settings.py using mysqlclient and utf8mb4 charset, then apply migrations with python manage.py migrate."})
        Lesson.objects.get_or_create(course=c1, order=3, defaults={"title": "Responsive UI with Bootstrap 5", "content": "Use Bootstrap grid, cards, navbars, forms, and utility classes to build mobile-friendly interfaces without heavy JS frameworks."})
        Lesson.objects.get_or_create(course=c2, order=1, defaults={"title": "Database Normalization (1NF–3NF)", "content": "Eliminate redundancy and ensure referential integrity using primary keys and foreign key relationships."})

        enrollment, _ = Enrollment.objects.get_or_create(student=student, course=c1)
        LessonProgress.objects.get_or_create(enrollment=enrollment, lesson=l1, defaults={"completed": True, "completed_at": timezone.now()})

        Assignment.objects.get_or_create(
            course=c1,
            title="Build a CRUD Module in Django",
            defaults={
                "description": "Create a Django model, form, and views supporting Create, Read, Update, and Delete backed by MySQL.",
                "deadline": timezone.localdate() + timedelta(days=14),
                "max_marks": 100,
            },
        )

        quiz, _ = Quiz.objects.get_or_create(
            course=c1,
            title="Django Fundamentals Quiz",
            defaults={"description": "Test your understanding of Django MVT, ORM, and migrations."},
        )
        if not quiz.questions.exists():
            Question.objects.create(quiz=quiz, text="Which architectural pattern does Django follow?", option_a="MVC only", option_b="MVT (Model-View-Template)", option_c="MVVM", option_d="Singleton", correct_option="B")
            Question.objects.create(quiz=quiz, text="Which command applies pending migrations to MySQL?", option_a="python manage.py syncdb", option_b="python manage.py makemigrations", option_c="python manage.py migrate", option_d="python manage.py runserver", correct_option="C")
            Question.objects.create(quiz=quiz, text="Which MySQL charset properly supports all Unicode characters and emojis?", option_a="latin1", option_b="ascii", option_c="utf8mb4", option_d="cp1252", correct_option="C")

        if not QuizAttempt.objects.filter(quiz=quiz, student=student).exists():
            QuizAttempt.objects.create(quiz=quiz, student=student, score=2, total_questions=3, percentage=Decimal("66.67"))

        self.stdout.write(self.style.SUCCESS(f"LMS ready: {Course.objects.count()} courses, {Lesson.objects.count()} lessons, {Question.objects.count()} quiz questions."))
