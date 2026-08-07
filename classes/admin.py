from django.contrib import admin

from .models import SchoolClass, ClassTeacher


class SchoolClassAdmin(admin.ModelAdmin):
     
    list_display = ['name', 'nickname', 'description']
    search_fields = ['name']

class ClassTeacherAdmin(admin.ModelAdmin):
    list_display = ['teacher', 'school_class', 'session']


admin.site.register(SchoolClass, SchoolClassAdmin)
admin.site.register(ClassTeacher, ClassTeacherAdmin)

