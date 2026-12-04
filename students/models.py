from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Student(models.Model):

    roll_number = models.CharField(
        max_length=20,
        unique=True
    )

    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=15)

    date_of_birth = models.DateField()

    address = models.TextField()

    def __str__(self):
        return self.name
    
class Course(models.Model):

    course_code = models.CharField(
        max_length=20,
        unique=True
    )

    title = models.CharField(max_length=100)

    description = models.TextField()

    duration = models.CharField(max_length=50)

    def __str__(self):
        return self.title
    
class Enrollment(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='enrollments'
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='enrollments'
    )

    admission_date = models.DateField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'course'],
                name='unique_student_course'
            )
        ]

    def __str__(self):
        return f"{self.student.name} - {self.course.title}"

class Marks(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='marks'
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='marks'
    )

    subject = models.CharField(max_length=100)

    marks_obtained = models.IntegerField(
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100)
        ]
    )

    def __str__(self):
        return f"{self.student.name} - {self.subject}"
    
class Attendance(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='attendance_records'
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='attendance_records'
    )

    date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=[
            ('Present', 'Present'),
            ('Absent', 'Absent')
        ]
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'course', 'date'],
                name='unique_student_course_attendance'
            )
        ]

    def __str__(self):
        return f"{self.student.name} - {self.status}"
