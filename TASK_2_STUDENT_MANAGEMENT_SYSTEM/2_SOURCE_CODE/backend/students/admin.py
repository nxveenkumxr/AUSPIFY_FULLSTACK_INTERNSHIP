from django.contrib import admin

from .models import AcademicRecord, Attendance, Department, Student


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "created_at")
    search_fields = ("name", "code")


class AttendanceInline(admin.TabularInline):
    model = Attendance
    extra = 0


class AcademicRecordInline(admin.TabularInline):
    model = AcademicRecord
    extra = 0


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("student_id", "full_name", "email", "department", "year_of_study", "admission_date")
    list_filter = ("department", "year_of_study", "gender")
    search_fields = ("student_id", "full_name", "email", "phone_number")
    inlines = (AttendanceInline, AcademicRecordInline)


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ("student", "date", "status", "remarks")
    list_filter = ("status", "date")
    search_fields = ("student__student_id", "student__full_name")


@admin.register(AcademicRecord)
class AcademicRecordAdmin(admin.ModelAdmin):
    list_display = ("student", "semester", "subject_code", "subject_name", "marks_obtained", "max_marks", "grade")
    list_filter = ("semester", "grade")
    search_fields = ("student__student_id", "student__full_name", "subject_code", "subject_name")
