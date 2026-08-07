from django.contrib import admin
from .models import Attendance, AttendanceRecord


class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['school_class', 'term', 'date', 'teacher']
    list_filter = ['term', 'school_class', 'date']
    search_fields = ['school_class__name', 'teacher__username']
    date_hierarchy = 'date'
    ordering = ['-date']

class AttendanceRecordAdmin(admin.ModelAdmin):
    list_display = ['id', 'student', 'attendance', 'status']
    list_filter = ['status', 'attendance__term', 'attendance__school_class']
    search_fields = ['student__first_name', 'student__last_name', 
                     'student__admission_number']
    ordering = ['-attendance__date']


admin.site.register(Attendance, AttendanceAdmin)
admin.site.register(AttendanceRecord, AttendanceRecordAdmin)


