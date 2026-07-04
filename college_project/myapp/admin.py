

# Register your models here.
from django.contrib import admin
from .models import Student, Department, Course

admin.site.register(Student)
admin.site.register(Department)
admin.site.register(Course)