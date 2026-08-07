from django.contrib import admin

from .models import Student, Parent, StudentEnrollment


class StudentAdmin(admin.ModelAdmin):
    list_display = ['admission_number', 'first_name', 'middle_name', 'last_name', 
                    'date_of_birth', 'gender', 'address']
    list_filter = ['first_name', 'last_name']
    search_fields = ['admission_number', 'first_name', 'last_name']
    ordering = ['last_name', 'first_name']

class ParentAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'student']


class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'school_class', 'session', 'date_enrolled']
    list_filter = ['session', 'school_class']
    search_fields = ['student__first_name', 'student__last_name', 
                     'student__admission_number']
    ordering = ['-session', 'school_class']


admin.site.register(Student, StudentAdmin)
admin.site.register(Parent, ParentAdmin)
admin.site.register(StudentEnrollment, EnrollmentAdmin)

