from django import forms
from .models import Student
from .models import Student, Attendance, Marks

class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = [
            "name",
            "roll_number",
            "email",
            "phone",
            "gender",
            "course",
            "year",
            "address",
        ]

        widgets = {

            "name": forms.TextInput(attrs={
                "class":"form-control",
                "placeholder":"Enter Full Name"
            }),

            "roll_number": forms.TextInput(attrs={
                "class":"form-control",
                "placeholder":"Enter 6 Digit Roll Number"
            }),

            "email": forms.EmailInput(attrs={
                "class":"form-control",
                "placeholder":"Enter Email"
            }),

            "phone": forms.TextInput(attrs={
                "class":"form-control",
                "placeholder":"Enter Mobile Number"
            }),

            "gender": forms.Select(attrs={
                "class":"form-select"
            }),

            "course": forms.Select(attrs={
                "class":"form-select"
            }),

            "year": forms.Select(attrs={
                "class":"form-select"
            }),

            "address": forms.Textarea(attrs={
                "class":"form-control",
                "rows":4,
                "placeholder":"Enter Address"
            }),
        }
class AttendanceForm(forms.ModelForm):

    class Meta:
        model = Attendance

        fields = [
            "student",
            "date",
            "status",
        ]

        widgets = {

            "student": forms.Select(attrs={
                "class":"form-select"
            }),

            "date": forms.DateInput(attrs={
                "class":"form-control",
                "type":"date"
            }),

            "status": forms.Select(attrs={
                "class":"form-select"
            }),
        }   
class MarksForm(forms.ModelForm):

    class Meta:
        model = Marks

        fields = [
            "student",
            "python",
            "java",
            "dbms",
            "os",
            "cn",
        ]

        widgets = {

            "student": forms.Select(attrs={
                "class":"form-select"
            }),

            "python": forms.NumberInput(attrs={
                "class":"form-control"
            }),

            "java": forms.NumberInput(attrs={
                "class":"form-control"
            }),

            "dbms": forms.NumberInput(attrs={
                "class":"form-control"
            }),

            "os": forms.NumberInput(attrs={
                "class":"form-control"
            }),

            "cn": forms.NumberInput(attrs={
                "class":"form-control"
            }),
        }             