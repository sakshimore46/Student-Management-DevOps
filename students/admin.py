from django.contrib import admin
from .models import Student, Course, Enrollment, Marks, Attendance

admin.site.register(Student)
admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Marks)
admin.site.register(Attendance)