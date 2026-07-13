from django.contrib import admin
from import_export import resources, fields
from import_export.admin import ImportExportModelAdmin
from import_export.widgets import ForeignKeyWidget

from .models import Student, Attendance, Marks


# ---------------- Student ----------------

class StudentResource(resources.ModelResource):
    class Meta:
        model = Student


@admin.register(Student)
class StudentAdmin(ImportExportModelAdmin):
    resource_class = StudentResource


# ---------------- Attendance ----------------

class AttendanceResource(resources.ModelResource):
    student = fields.Field(
        column_name='roll_number',
        attribute='student',
        widget=ForeignKeyWidget(Student, 'roll_number')
    )

    class Meta:
        model = Attendance


@admin.register(Attendance)
class AttendanceAdmin(ImportExportModelAdmin):
    resource_class = AttendanceResource


# ---------------- Marks ----------------

class MarksResource(resources.ModelResource):
    student = fields.Field(
        column_name='roll_number',
        attribute='student',
        widget=ForeignKeyWidget(Student, 'roll_number')
    )

    class Meta:
        model = Marks


@admin.register(Marks)
class MarksAdmin(ImportExportModelAdmin):
    resource_class = MarksResource