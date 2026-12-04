from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q, Avg
from .models import Student, Course, Enrollment, Marks, Attendance
from .forms import StudentForm, CourseForm, EnrollmentForm, MarksForm, AttendanceForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST

@login_required
@require_POST
def user_logout(request):
    logout(request)
    return redirect('user_login')

def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        else:
            messages.error(
                request,
                'Invalid username or password'
            )

    return render(request, 'students/login.html')

@login_required
def dashboard(request):

    total_students = Student.objects.count()

    total_courses = Course.objects.count()

    total_enrollments = Enrollment.objects.count()

    total_marks = Marks.objects.count()

    total_attendance = Attendance.objects.count()

    present_count = Attendance.objects.filter(
        status='Present'
    ).count()

    absent_count = Attendance.objects.filter(
        status='Absent'
    ).count()

    average_marks = Marks.objects.aggregate(
        Avg('marks_obtained')
    )['marks_obtained__avg']

    context = {
        'total_students': total_students,
        'total_courses': total_courses,
        'total_enrollments': total_enrollments,
        'total_marks': total_marks,
        'total_attendance': total_attendance,
        'present_count': present_count,
        'absent_count': absent_count,
        'average_marks': average_marks,
    }

    return render(
        request,
        'students/dashboard.html',
        context
    )

@login_required
def student_create(request):

    if request.method == 'POST':

        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(
        request,
        'students/student_form.html',
        {'form': form, 'title': 'Add Student'}
    )

@login_required
def student_list(request):

    query = request.GET.get('q', '')

    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(roll_number__icontains=query) |
            Q(email__icontains=query)
        )

    return render(
        request,
        'students/student_list.html',
        {
            'students': students,
            'query': query
        }
    )
    
@login_required    
def student_update(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'students/student_form.html',
        {'form': form, 'title': 'Update Student'}
    )

@login_required
def student_delete(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(
        request,
        'students/student_confirm_delete.html',
        {'student': student}
    )

@login_required
def course_create(request):

    if request.method == 'POST':

        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('course_list')

    else:
        form = CourseForm()

    return render(
        request,
        'students/course_form.html',
        {
            'form': form,
            'title': 'Add Course'
        }
    )

@login_required
def course_list(request):

    courses = Course.objects.all()

    return render(
        request,
        'students/course_list.html',
        {'courses': courses}
    )

@login_required
def course_update(request, id):

    course = get_object_or_404(Course, id=id)

    if request.method == 'POST':

        form = CourseForm(
            request.POST,
            instance=course
        )

        if form.is_valid():
            form.save()
            return redirect('course_list')

    else:
        form = CourseForm(instance=course)

    return render(
        request,
        'students/course_form.html',
        {
            'form': form,
            'title': 'Update Course'
        }
    )

@login_required
def course_delete(request, id):

    course = get_object_or_404(Course, id=id)

    if request.method == 'POST':

        course.delete()
        return redirect('course_list')

    return render(
        request,
        'students/course_confirm_delete.html',
        {'course': course}
    )
    
@login_required    
def enrollment_create(request):

    if request.method == 'POST':

        form = EnrollmentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('enrollment_list')

    else:
        form = EnrollmentForm()

    return render(
        request,
        'students/enrollment_form.html',
        {
            'form': form,
            'title': 'Enroll Student'
        }
    )

@login_required
def enrollment_list(request):

    enrollments = Enrollment.objects.select_related(
        'student',
        'course'
    ).all()

    return render(
        request,
        'students/enrollment_list.html',
        {'enrollments': enrollments}
    )

@login_required    
def enrollment_update(request, id):

    enrollment = get_object_or_404(
        Enrollment,
        id=id
    )

    if request.method == 'POST':

        form = EnrollmentForm(
            request.POST,
            instance=enrollment
        )

        if form.is_valid():
            form.save()
            return redirect('enrollment_list')

    else:
        form = EnrollmentForm(instance=enrollment)

    return render(
        request,
        'students/enrollment_form.html',
        {
            'form': form,
            'title': 'Update Enrollment'
        }
    )

@login_required
def enrollment_delete(request, id):

    enrollment = get_object_or_404(
        Enrollment,
        id=id
    )

    if request.method == 'POST':
        enrollment.delete()
        return redirect('enrollment_list')

    return render(
        request,
        'students/enrollment_confirm_delete.html',
        {'enrollment': enrollment}
    )
    
@login_required
def marks_list(request):

    marks = Marks.objects.select_related(
        'student', 'course'
    )

    return render(
        request,
        'students/marks_list.html',
        {'marks': marks}
    )

@login_required
def marks_create(request):

    if request.method == 'POST':
        form = MarksForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('marks_list')

    else:
        form = MarksForm()

    return render(
        request,
        'students/marks_form.html',
        {'form': form, 'title': 'Add Marks'}
    )

@login_required
def marks_update(request, id):

    marks = get_object_or_404(Marks, id=id)

    if request.method == 'POST':
        form = MarksForm(request.POST, instance=marks)

        if form.is_valid():
            form.save()
            return redirect('marks_list')

    else:
        form = MarksForm(instance=marks)

    return render(
        request,
        'students/marks_form.html',
        {'form': form, 'title': 'Update Marks'}
    )

@login_required
def marks_delete(request, id):

    marks = get_object_or_404(Marks, id=id)

    if request.method == 'POST':
        marks.delete()
        return redirect('marks_list')

    return render(
        request,
        'students/marks_confirm_delete.html',
        {'marks': marks}
    )
 
@login_required    
def attendance_list(request):

    status = request.GET.get('status', '')

    attendance = Attendance.objects.select_related(
        'student', 'course'
    ).order_by('-date')

    if status:
        attendance = attendance.filter(status=status)

    return render(
        request,
        'students/attendance_list.html',
        {
            'attendance': attendance,
            'selected_status': status
        }
    )

@login_required
def attendance_create(request):

    if request.method == 'POST':
        form = AttendanceForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('attendance_list')

    else:
        form = AttendanceForm()

    return render(
        request,
        'students/attendance_form.html',
        {'form': form, 'title': 'Mark Attendance'}
    )

@login_required
def attendance_update(request, id):

    attendance = get_object_or_404(Attendance, id=id)

    if request.method == 'POST':
        form = AttendanceForm(
            request.POST,
            instance=attendance
        )

        if form.is_valid():
            form.save()
            return redirect('attendance_list')

    else:
        form = AttendanceForm(instance=attendance)

    return render(
        request,
        'students/attendance_form.html',
        {'form': form, 'title': 'Update Attendance'}
    )

@login_required
def attendance_delete(request, id):

    attendance = get_object_or_404(Attendance, id=id)

    if request.method == 'POST':
        attendance.delete()
        return redirect('attendance_list')

    return render(
        request,
        'students/attendance_confirm_delete.html',
        {'attendance': attendance}
    )



