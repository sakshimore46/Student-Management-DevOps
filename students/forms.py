from django import forms
from .models import Student, Course, Enrollment, Marks, Attendance


class StudentForm(forms.ModelForm):
    date_of_birth = forms.DateField(
        input_formats=['%d/%m/%Y'],
        widget=forms.DateInput(
            format='%d/%m/%Y',
            attrs={
                'class': 'form-control',
                'placeholder': 'DD/MM/YYYY'
            }
        )
    )


    class Meta:
        model = Student
        fields = [
            'roll_number',
            'name',
            'email',
            'phone',
            'date_of_birth',
            'address'
        ]


class CourseForm(forms.ModelForm):

    class Meta:
        model = Course

        fields = [
            'course_code',
            'title',
            'description',
            'duration'
        ]

        widgets = {
            'description': forms.Textarea(
                attrs={'rows': 4}
            )
        }
    
class EnrollmentForm(forms.ModelForm):

    class Meta:
        model = Enrollment

        fields = [
            'student',
            'course'
        ]

        widgets = {
            'student': forms.Select(
                attrs={'class': 'form-control'}
            ),

            'course': forms.Select(
                attrs={'class': 'form-control'}
            )
        }

    def clean(self):
        cleaned_data = super().clean()

        student = cleaned_data.get('student')
        course = cleaned_data.get('course')

        if student and course:

            existing = Enrollment.objects.filter(
                student=student,
                course=course
            ).exclude(pk=self.instance.pk)

            if existing.exists():
                raise forms.ValidationError(
                    "This student is already enrolled in this course."
                )

        return cleaned_data
    
class MarksForm(forms.ModelForm):

    class Meta:
        model = Marks
        fields = [
            'student',
            'course',
            'subject',
            'marks_obtained'
        ]

        widgets = {
            'subject': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'marks_obtained': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0,
                'max': 100
            }),
        }
        
class AttendanceForm(forms.ModelForm):

    class Meta:
        model = Attendance
        fields = [
            'student',
            'course',
            'date',
            'status'
        ]

        widgets = {
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'status': forms.Select(attrs={
                'class': 'form-control'
            }),
        }

    def clean(self):
        cleaned_data = super().clean()

        student = cleaned_data.get('student')
        course = cleaned_data.get('course')
        date = cleaned_data.get('date')

        if student and course and date:
            existing = Attendance.objects.filter(
                student=student,
                course=course,
                date=date
            ).exclude(pk=self.instance.pk)

            if existing.exists():
                raise forms.ValidationError(
                    "Attendance is already marked for this student on this date."
                )

        return cleaned_data