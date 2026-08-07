from django.contrib import admin

from .models import SchoolSession, Term


class SchoolSessionAdmin(admin.ModelAdmin):
    list_display = ['start_year', 'end_year', 'is_current']
    list_filter = ['is_current']

class TermAdmin(admin.ModelAdmin):
    list_display = ['session', 'name', 'start_date', 'end_date', 'is_current']
    list_filter = ['session', 'name', 'is_current']
    search_fields = ['name', 'session__name']


admin.site.register(SchoolSession, SchoolSessionAdmin)
admin.site.register(Term, TermAdmin)
