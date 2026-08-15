from django import forms
from .models import Attendance, AttendanceRecord


class AttendanceCreationForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['school_class', 'term', 'date', 'teacher']

class AttendanceChangeForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['school_class', 'term', 'date', 'teacher']

class AttendanceRecordCreationForm(forms.ModelForm):
    class Meta:
        model = AttendanceRecord
        fields = ['attendance', 'student', 'status', 'remarks']

class AttendanceRecordChangeForm(forms.ModelForm):
    class Meta:
        model = AttendanceRecord
        fields = ['attendance', 'student', 'status', 'remarks']
