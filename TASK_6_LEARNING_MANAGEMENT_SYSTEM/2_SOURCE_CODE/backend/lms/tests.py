"""Automated tests for Task 6 — Learning Management System (LMS)."""
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Assignment, Course, Enrollment, Lesson, Question, Quiz, QuizAttempt, Submission, UserProfile


class LmsTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.admin = User.objects.create_superuser("adm_l", "a@l.com", "Strong!123")
        UserProfile.objects.create(user=self.admin, role=UserProfile.Role.ADMIN)
        self.inst = User.objects.create_user("inst_l", "i@l.com", "Strong!123")
        UserProfile.objects.create(user=self.inst, role=UserProfile.Role.INSTRUCTOR)
        self.stud = User.objects.create_user("stud_l", "s@l.com", "Strong!123")
        UserProfile.objects.create(user=self.stud, role=UserProfile.Role.STUDENT)

        self.course = Course.objects.create(instructor=self.inst, title="Django 101", description="Learn Django", category="Web", duration="4 Weeks")
        self.lesson = Lesson.objects.create(course=self.course, title="Intro", content="Hello", order=1)
        self.quiz = Quiz.objects.create(course=self.course, title="Quiz 1")
        self.q1 = Question.objects.create(quiz=self.quiz, text="2+2?", option_a="3", option_b="4", option_c="5", option_d="6", correct_option="B")
        self.q2 = Question.objects.create(quiz=self.quiz, text="Django lang?", option_a="Python", option_b="Ruby", option_c="Go", option_d="Rust", correct_option="A")
        self.assignment = Assignment.objects.create(course=self.course, title="HW 1", description="Do HW")

    def test_enroll_progress_quiz_and_assignment_flow(self):
        self.client.force_login(self.stud)
        self.client.post(reverse("enroll_course", args=[self.course.pk]))
        enrollment = Enrollment.objects.get(student=self.stud, course=self.course)
        self.assertEqual(enrollment.progress_percentage, 0.0)

        self.client.post(reverse("toggle_lesson_complete", args=[self.lesson.pk]))
        self.assertEqual(enrollment.progress_percentage, 100.0)

        # Take quiz (1 right, 1 wrong -> 50%)
        resp = self.client.post(reverse("take_quiz", args=[self.quiz.pk]), {f"q_{self.q1.id}": "B", f"q_{self.q2.id}": "C"})
        attempt = QuizAttempt.objects.get(student=self.stud, quiz=self.quiz)
        self.assertEqual(attempt.score, 1)
        self.assertEqual(attempt.percentage, Decimal("50.00"))
        self.assertRedirects(resp, reverse("quiz_result", args=[attempt.pk]))

        # Submit assignment
        self.client.post(reverse("submit_assignment", args=[self.assignment.pk]), {"notes": "Done!"})
        sub = Submission.objects.get(student=self.stud, assignment=self.assignment)

        # Instructor evaluates
        self.client.force_login(self.inst)
        self.client.post(reverse("instructor_evaluate", args=[sub.pk]), {"marks": "92.50", "feedback": "Well done!"})
        sub.refresh_from_db()
        self.assertEqual(sub.status, Submission.Status.EVALUATED)
        self.assertEqual(sub.marks, Decimal("92.50"))
