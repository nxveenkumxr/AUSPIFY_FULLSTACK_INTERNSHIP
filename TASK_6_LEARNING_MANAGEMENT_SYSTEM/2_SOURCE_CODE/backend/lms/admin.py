from django.contrib import admin

from .models import Assignment, Course, Enrollment, Lesson, Question, Quiz, QuizAttempt, Submission, UserProfile

admin.site.register(UserProfile)
admin.site.register(Course)
admin.site.register(Lesson)
admin.site.register(Enrollment)
admin.site.register(Assignment)
admin.site.register(Submission)
admin.site.register(Quiz)
admin.site.register(Question)
admin.site.register(QuizAttempt)
