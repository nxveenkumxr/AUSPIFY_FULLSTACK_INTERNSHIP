"""Views for Task 6 — Learning Management System (LMS)."""
import mimetypes
from decimal import Decimal
from functools import wraps

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Count, Q
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import (
    AssignmentForm,
    CourseForm,
    EvaluateSubmissionForm,
    LessonForm,
    LoginForm,
    QuestionForm,
    QuizForm,
    StudentRegisterForm,
    SubmissionForm,
)
from .models import (
    Assignment,
    Course,
    Enrollment,
    Lesson,
    LessonProgress,
    Question,
    Quiz,
    QuizAttempt,
    Submission,
    UserProfile,
)


def _get_role(user):
    if user.is_staff:
        return "admin"
    prof, _ = UserProfile.objects.get_or_create(user=user)
    return prof.role


def role_required(*roles):
    def decorator(view_func):
        @login_required(login_url="login")
        @wraps(view_func)
        def _wrapped(request, *args, **kwargs):
            if _get_role(request.user) not in roles:
                messages.error(request, "You do not have permission to access that page.")
                return redirect("dashboard")
            return view_func(request, *args, **kwargs)

        return _wrapped

    return decorator


# ---------- Public Views ----------
def home(request):
    courses = Course.objects.filter(status=Course.Status.PUBLISHED).select_related("instructor").annotate(
        lesson_count=Count("lessons", distinct=True),
        student_count=Count("enrollments", distinct=True),
    )[:6]
    stats = {
        "courses": Course.objects.filter(status=Course.Status.PUBLISHED).count(),
        "instructors": UserProfile.objects.filter(role=UserProfile.Role.INSTRUCTOR).count(),
        "students": UserProfile.objects.filter(role=UserProfile.Role.STUDENT).count(),
    }
    return render(request, "lms/home.html", {"courses": courses, "stats": stats})


def course_list(request):
    qs = Course.objects.filter(status=Course.Status.PUBLISHED).select_related("instructor").annotate(
        lesson_count=Count("lessons", distinct=True),
        student_count=Count("enrollments", distinct=True),
    )
    q = request.GET.get("q", "").strip()
    level = request.GET.get("level", "").strip()
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(category__icontains=q) | Q(description__icontains=q))
    if level:
        qs = qs.filter(level=level)
    return render(request, "lms/course_list.html", {"courses": qs, "q": q, "level": level, "levels": Course.Level.choices})


def course_detail(request, pk):
    course = get_object_or_404(Course.objects.select_related("instructor"), pk=pk)
    if course.status != Course.Status.PUBLISHED:
        if not request.user.is_authenticated or (not request.user.is_staff and course.instructor_id != request.user.id):
            raise Http404("Course not available.")

    lessons = course.lessons.all()
    assignments = course.assignments.all()
    quizzes = course.quizzes.annotate(q_count=Count("questions"))

    enrollment = None
    completed_ids = set()
    submitted_map = {}
    if request.user.is_authenticated:
        enrollment = Enrollment.objects.filter(student=request.user, course=course).first()
        if enrollment:
            completed_ids = set(enrollment.lesson_progress.filter(completed=True).values_list("lesson_id", flat=True))
        for sub in Submission.objects.filter(student=request.user, assignment__course=course):
            submitted_map[sub.assignment_id] = sub

    return render(
        request,
        "lms/course_detail.html",
        {
            "course": course,
            "lessons": lessons,
            "assignments": assignments,
            "quizzes": quizzes,
            "enrollment": enrollment,
            "completed_ids": completed_ids,
            "submitted_map": submitted_map,
        },
    )


# ---------- Auth ----------
def user_register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = StudentRegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        UserProfile.objects.create(user=user, role=UserProfile.Role.STUDENT)
        login(request, user)
        messages.success(request, "Student account created! Start enrolling in courses.")
        return redirect("student_dashboard")
    return render(request, "auth/register.html", {"form": form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = LoginForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect(request.GET.get("next") or "dashboard")
    if request.method == "POST":
        messages.error(request, "Invalid username or password.")
    return render(request, "auth/login.html", {"form": form})


@require_POST
@login_required
def user_logout(request):
    logout(request)
    return redirect("home")


@login_required
def dashboard(request):
    role = _get_role(request.user)
    if role == "admin":
        return redirect("admin_dashboard")
    if role == "instructor":
        return redirect("instructor_dashboard")
    return redirect("student_dashboard")


# ---------- Student ----------
@role_required("student")
def student_dashboard(request):
    enrollments = Enrollment.objects.filter(student=request.user).select_related("course", "course__instructor")
    attempts = QuizAttempt.objects.filter(student=request.user).select_related("quiz", "quiz__course")[:6]
    submissions = Submission.objects.filter(student=request.user).select_related("assignment", "assignment__course")[:6]
    return render(
        request,
        "student/dashboard.html",
        {"enrollments": enrollments, "attempts": attempts, "submissions": submissions},
    )


@role_required("student")
@require_POST
def enroll_course(request, pk):
    course = get_object_or_404(Course, pk=pk, status=Course.Status.PUBLISHED)
    _, created = Enrollment.objects.get_or_create(student=request.user, course=course)
    if created:
        messages.success(request, f"Enrolled in '{course.title}'!")
    else:
        messages.info(request, f"You are already enrolled in '{course.title}'.")
    return redirect("course_detail", pk=course.pk)


@role_required("student")
@require_POST
def toggle_lesson_complete(request, lesson_id):
    lesson = get_object_or_404(Lesson.objects.select_related("course"), pk=lesson_id)
    enrollment = get_object_or_404(Enrollment, student=request.user, course=lesson.course)
    prog, _ = LessonProgress.objects.get_or_create(enrollment=enrollment, lesson=lesson)
    prog.completed = not prog.completed
    prog.completed_at = timezone.now() if prog.completed else None
    prog.save()
    messages.success(request, f"Lesson marked as {'completed' if prog.completed else 'incomplete'}.")
    return redirect("course_detail", pk=lesson.course_id)


@login_required
def download_material(request, lesson_id):
    lesson = get_object_or_404(Lesson.objects.select_related("course"), pk=lesson_id)
    enrolled = Enrollment.objects.filter(student=request.user, course=lesson.course).exists()
    if not (enrolled or request.user.is_staff or lesson.course.instructor_id == request.user.id):
        messages.error(request, "Enroll in the course to download learning materials.")
        return redirect("course_detail", pk=lesson.course_id)
    if not lesson.material:
        raise Http404("No material file attached.")
    ctype, _ = mimetypes.guess_type(lesson.material.name)
    return FileResponse(lesson.material.open("rb"), as_attachment=True, content_type=ctype or "application/octet-stream")


@role_required("student")
def submit_assignment(request, assignment_id):
    assignment = get_object_or_404(Assignment.objects.select_related("course"), pk=assignment_id)
    get_object_or_404(Enrollment, student=request.user, course=assignment.course)
    existing = Submission.objects.filter(assignment=assignment, student=request.user).first()
    form = SubmissionForm(request.POST or None, request.FILES or None, instance=existing)
    if request.method == "POST" and form.is_valid():
        sub = form.save(commit=False)
        sub.assignment = assignment
        sub.student = request.user
        sub.status = Submission.Status.SUBMITTED
        sub.save()
        messages.success(request, "Assignment submitted successfully!")
        return redirect("course_detail", pk=assignment.course_id)
    return render(request, "student/submit_assignment.html", {"assignment": assignment, "form": form, "existing": existing})


@role_required("student")
def take_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz.objects.select_related("course"), pk=quiz_id)
    get_object_or_404(Enrollment, student=request.user, course=quiz.course)
    questions = list(quiz.questions.all())
    if request.method == "POST":
        if not questions:
            messages.warning(request, "This quiz has no questions yet.")
            return redirect("course_detail", pk=quiz.course_id)
        score = 0
        for q in questions:
            selected = request.POST.get(f"q_{q.id}", "").upper()
            if selected == q.correct_option:
                score += 1
        total = len(questions)
        pct = round(Decimal(score) / Decimal(total) * Decimal("100"), 2)
        attempt = QuizAttempt.objects.create(
            quiz=quiz,
            student=request.user,
            score=score,
            total_questions=total,
            percentage=pct,
        )
        return redirect("quiz_result", attempt_id=attempt.pk)
    return render(request, "student/take_quiz.html", {"quiz": quiz, "questions": questions})


@role_required("student")
def quiz_result(request, attempt_id):
    attempt = get_object_or_404(QuizAttempt.objects.select_related("quiz", "quiz__course"), pk=attempt_id, student=request.user)
    return render(request, "student/quiz_result.html", {"attempt": attempt})


# ---------- Instructor ----------
@role_required("instructor")
def instructor_dashboard(request):
    courses = Course.objects.filter(instructor=request.user).annotate(
        student_count=Count("enrollments", distinct=True),
        lesson_count=Count("lessons", distinct=True),
    )
    pending_subs = Submission.objects.filter(assignment__course__instructor=request.user, status=Submission.Status.SUBMITTED).count()
    return render(
        request,
        "instructor/dashboard.html",
        {"courses": courses, "pending_subs": pending_subs},
    )


@role_required("instructor")
def instructor_course_create(request):
    form = CourseForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        c = form.save(commit=False)
        c.instructor = request.user
        c.save()
        messages.success(request, f"Course '{c.title}' created!")
        return redirect("instructor_course_manage", pk=c.pk)
    return render(request, "instructor/course_form.html", {"form": form, "page_title": "Create Course"})


@role_required("instructor")
def instructor_course_edit(request, pk):
    course = get_object_or_404(Course, pk=pk, instructor=request.user)
    form = CourseForm(request.POST or None, request.FILES or None, instance=course)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Course updated.")
        return redirect("instructor_course_manage", pk=course.pk)
    return render(request, "instructor/course_form.html", {"form": form, "page_title": "Edit Course"})


@role_required("instructor")
@require_POST
def instructor_course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk, instructor=request.user)
    course.delete()
    messages.success(request, "Course deleted.")
    return redirect("instructor_dashboard")


@role_required("instructor")
def instructor_course_manage(request, pk):
    course = get_object_or_404(Course, pk=pk, instructor=request.user)
    return render(
        request,
        "instructor/course_manage.html",
        {
            "course": course,
            "lessons": course.lessons.all(),
            "assignments": course.assignments.annotate(sub_count=Count("submissions")),
            "quizzes": course.quizzes.annotate(q_count=Count("questions")),
            "enrollments": course.enrollments.select_related("student"),
            "lesson_form": LessonForm(),
            "assignment_form": AssignmentForm(),
            "quiz_form": QuizForm(),
        },
    )


@role_required("instructor")
@require_POST
def instructor_add_lesson(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk, instructor=request.user)
    form = LessonForm(request.POST, request.FILES)
    if form.is_valid():
        lesson = form.save(commit=False)
        lesson.course = course
        lesson.save()
        messages.success(request, "Lesson added.")
    return redirect("instructor_course_manage", pk=course.pk)


@role_required("instructor")
@require_POST
def instructor_add_assignment(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk, instructor=request.user)
    form = AssignmentForm(request.POST)
    if form.is_valid():
        a = form.save(commit=False)
        a.course = course
        a.save()
        messages.success(request, "Assignment created.")
    return redirect("instructor_course_manage", pk=course.pk)


@role_required("instructor")
@require_POST
def instructor_add_quiz(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk, instructor=request.user)
    form = QuizForm(request.POST)
    if form.is_valid():
        q = form.save(commit=False)
        q.course = course
        q.save()
        messages.success(request, "Quiz created! Now add questions.")
        return redirect("instructor_manage_quiz", quiz_id=q.pk)
    return redirect("instructor_course_manage", pk=course.pk)


@role_required("instructor")
def instructor_manage_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz.objects.select_related("course"), pk=quiz_id, course__instructor=request.user)
    form = QuestionForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        q = form.save(commit=False)
        q.quiz = quiz
        q.save()
        messages.success(request, "Question added to quiz.")
        return redirect("instructor_manage_quiz", quiz_id=quiz.pk)
    return render(request, "instructor/manage_quiz.html", {"quiz": quiz, "questions": quiz.questions.all(), "form": form})


@role_required("instructor")
def instructor_submissions(request, assignment_id):
    assignment = get_object_or_404(Assignment.objects.select_related("course"), pk=assignment_id, course__instructor=request.user)
    submissions = assignment.submissions.select_related("student")
    return render(request, "instructor/submissions.html", {"assignment": assignment, "submissions": submissions})


@role_required("instructor")
def instructor_evaluate(request, submission_id):
    sub = get_object_or_404(
        Submission.objects.select_related("assignment", "assignment__course", "student"),
        pk=submission_id,
        assignment__course__instructor=request.user,
    )
    form = EvaluateSubmissionForm(request.POST or None, instance=sub)
    if request.method == "POST" and form.is_valid():
        obj = form.save(commit=False)
        obj.status = Submission.Status.EVALUATED
        obj.save()
        messages.success(request, f"Evaluation saved for {sub.student.username}.")
        return redirect("instructor_submissions", assignment_id=sub.assignment_id)
    return render(request, "instructor/evaluate.html", {"submission": sub, "form": form})


# ---------- Administrator ----------
@role_required("admin")
def admin_dashboard(request):
    return render(
        request,
        "admin_panel/dashboard.html",
        {
            "total_users": User.objects.filter(is_staff=False).count(),
            "total_instructors": UserProfile.objects.filter(role=UserProfile.Role.INSTRUCTOR).count(),
            "total_students": UserProfile.objects.filter(role=UserProfile.Role.STUDENT).count(),
            "total_courses": Course.objects.count(),
            "total_enrollments": Enrollment.objects.count(),
            "total_attempts": QuizAttempt.objects.count(),
            "courses": Course.objects.select_related("instructor").annotate(enroll_count=Count("enrollments")),
            "profiles": UserProfile.objects.select_related("user").all().order_by("-created_at")[:15],
        },
    )
