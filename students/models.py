from django.db import models
from django.core.validators import (
    RegexValidator,
    MinValueValidator,
    MaxValueValidator,
)

# Validators
phone_validator = RegexValidator(
    regex=r'^[6-9]\d{9}$',
    message="Enter a valid 10-digit mobile number."
)

roll_validator = RegexValidator(
    regex=r'^\d{6}$',
    message="Roll number must contain exactly 6 digits."
)


class Student(models.Model):

    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
    ]

    COURSE_CHOICES = [
        ("CSE", "Computer Science"),
        ("ECE", "Electronics"),
        ("EEE", "Electrical"),
        ("IT", "Information Technology"),
        ("MECH", "Mechanical"),
        ("CIVIL", "Civil"),
    ]

    YEAR_CHOICES = [
        (1, "1st Year"),
        (2, "2nd Year"),
        (3, "3rd Year"),
        (4, "4th Year"),
    ]

    name = models.CharField(max_length=100)

    roll_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[roll_validator]
    )

    email = models.EmailField(unique=True)

    phone = models.CharField(
        max_length=10,
        validators=[phone_validator]
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    course = models.CharField(
        max_length=20,
        choices=COURSE_CHOICES
    )

    year = models.IntegerField(
        choices=YEAR_CHOICES
    )

    address = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Attendance(models.Model):

    STATUS_CHOICES = [
        ("Present", "Present"),
        ("Absent", "Absent"),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES
    )

    class Meta:
        unique_together = ('student', 'date')

    def __str__(self):
        return f"{self.student.name} - {self.date}"


class Marks(models.Model):

    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE
    )

    python = models.PositiveIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )

    java = models.PositiveIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )

    dbms = models.PositiveIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )

    os = models.PositiveIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )

    cn = models.PositiveIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )

    total = models.PositiveIntegerField(default=0)
    percentage = models.FloatField(default=0)
    grade = models.CharField(max_length=2, blank=True)
    result = models.CharField(max_length=10, blank=True)

    def save(self, *args, **kwargs):

        self.total = (
            self.python +
            self.java +
            self.dbms +
            self.os +
            self.cn
        )

        self.percentage = self.total / 5

        if self.percentage >= 90:
            self.grade = "A+"
        elif self.percentage >= 80:
            self.grade = "A"
        elif self.percentage >= 70:
            self.grade = "B"
        elif self.percentage >= 60:
            self.grade = "C"
        elif self.percentage >= 50:
            self.grade = "D"
        else:
            self.grade = "F"

        if (
            self.python >= 35 and
            self.java >= 35 and
            self.dbms >= 35 and
            self.os >= 35 and
            self.cn >= 35
        ):
            self.result = "Pass"
        else:
            self.result = "Fail"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.student.name