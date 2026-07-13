from datetime import date

from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Count, Avg

from .models import Student, Attendance, Marks
from .forms import StudentForm, AttendanceForm, MarksForm
from django.db.models import Count, Avg, Q
from django.db.models import Q

def home(request):
    return render(request, "students/home.html")




def student_list(request):
    search = request.GET.get("search", "")
    sort = request.GET.get("sort", "")

    students = Student.objects.all()

    # Search by name
    if search:
        students = students.filter(name__icontains=search)

    # Sort by name
    if sort == "name":
        students = students.order_by("name")
    else:
        students = students.order_by("id")

    paginator = Paginator(students, 5)

    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "students/student_list.html", {
        "page_obj": page_obj,
        "search": search,
        "sort": sort,
    })


def add_student(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("student_list")

        else:
            print(form.errors)

    else:

        form = StudentForm()


    return render(
        request,
        "students/add_student.html",
        {
            "form": form
        }
    )



def update_student(request, id):

    student = get_object_or_404(
        Student,
        id=id
    )


    if request.method == "POST":

        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():

            form.save()

            return redirect(
                "student_list"
            )

    else:

        form = StudentForm(
            instance=student
        )


    return render(
        request,
        "students/update_student.html",
        {
            "form": form
        }
    )



def delete_student(request, id):

    student = get_object_or_404(
        Student,
        id=id
    )


    if request.method == "POST":

        student.delete()

        return redirect(
            "student_list"
        )


    return render(
        request,
        "students/delete_student.html",
        {
            "student": student
        }
    )



def dashboard(request):

    total_students = Student.objects.count()

    male_students = Student.objects.filter(
        gender="Male"
    ).count()

    female_students = Student.objects.filter(
        gender="Female"
    ).count()



    first_year = Student.objects.filter(
        year=1
    ).count()

    second_year = Student.objects.filter(
        year=2
    ).count()

    third_year = Student.objects.filter(
        year=3
    ).count()

    fourth_year = Student.objects.filter(
        year=4
    ).count()



    courses = Student.objects.values(
        "course"
    ).annotate(
        total=Count("id")
    )


    total_courses = courses.count()



    # Attendance

    today = date.today()


    present_today = Attendance.objects.filter(
        date=today,
        status="Present"
    ).count()


    absent_today = Attendance.objects.filter(
        date=today,
        status="Absent"
    ).count()



    # Marks

    pass_students = Marks.objects.filter(
        result="Pass"
    ).count()


    fail_students = Marks.objects.filter(
        result="Fail"
    ).count()



    average_percentage = Marks.objects.aggregate(
        Avg("percentage")
    )["percentage__avg"] or 0



    context = {

        "total_students": total_students,

        "male_students": male_students,

        "female_students": female_students,


        "first_year": first_year,

        "second_year": second_year,

        "third_year": third_year,

        "fourth_year": fourth_year,


        "courses": courses,

        "total_courses": total_courses,


        "present_today": present_today,

        "absent_today": absent_today,


        "pass_students": pass_students,

        "fail_students": fail_students,


        "average_percentage": round(
            average_percentage,
            2
        ),

    }


    return render(
        request,
        "students/dashboard.html",
        context
    )



def attendance_list(request):
    search = request.GET.get("search", "")
    sort = request.GET.get("sort", "")

    attendance = Attendance.objects.select_related("student")

    # Search
    if search:
        attendance = attendance.filter(student__name__icontains=search)

    # Sort
    if sort == "name":
        attendance = attendance.order_by("student__name")
    else:
        attendance = attendance.order_by("-date")

    # Pagination
    paginator = Paginator(attendance, 5)

    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "students/attendance_list.html", {
        "page_obj": page_obj,
        "search": search,
        "sort": sort,
    })


def add_attendance(request):

    if request.method == "POST":

        form = AttendanceForm(
            request.POST
        )


        if form.is_valid():

            form.save()

            return redirect(
                "attendance_list"
            )

    else:

        form = AttendanceForm()



    return render(
        request,
        "students/add_attendance.html",
        {
            "form": form
        }
    )



def marks_list(request):
    search = request.GET.get("search", "")
    sort = request.GET.get("sort", "")

    marks = Marks.objects.select_related("student")

    # Search
    if search:
        marks = marks.filter(student__name__icontains=search)

    # Sort
    if sort == "name":
        marks = marks.order_by("student__name")
    else:
        marks = marks.order_by("student__id")

    # Pagination
    paginator = Paginator(marks, 5)

    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "students/marks_list.html", {
        "page_obj": page_obj,
        "search": search,
        "sort": sort,
    })



def add_marks(request):

    if request.method == "POST":

        form = MarksForm(
            request.POST
        )


        if form.is_valid():

            form.save()

            return redirect(
                "marks_list"
            )

    else:

        form = MarksForm()



    return render(
        request,
        "students/add_marks.html",
        {
            "form": form
        }
    )



def update_marks(request, id):

    marks = get_object_or_404(
        Marks,
        id=id
    )


    if request.method == "POST":

        form = MarksForm(
            request.POST,
            instance=marks
        )


        if form.is_valid():

            form.save()

            return redirect(
                "marks_list"
            )

    else:

        form = MarksForm(
            instance=marks
        )


    return render(
        request,
        "students/add_marks.html",
        {
            "form": form
        }
    )



def delete_marks(request, id):

    marks = get_object_or_404(
        Marks,
        id=id
    )


    if request.method == "POST":

        marks.delete()

        return redirect(
            "marks_list"
        )


    return render(
        request,
        "students/delete_marks.html",
        {
            "marks": marks
        }
    )



def result_card(request, id):

    marks = get_object_or_404(
        Marks,
        id=id
    )


    return render(
        request,
        "students/result_card.html",
        {
            "marks": marks
        }
    )



def analytics(request):

    total_students = Student.objects.count()

    total_attendance = Attendance.objects.count()

    present_count = Attendance.objects.filter(
        status="Present"
    ).count()

    absent_count = Attendance.objects.filter(
        status="Absent"
    ).count()

    total_marks = Marks.objects.count()



    context = {

        "total_students": total_students,

        "total_attendance": total_attendance,

        "present_count": present_count,

        "absent_count": absent_count,

        "total_marks": total_marks,

    }


    return render(
        request,
        "students/analytics.html",
        context
    )