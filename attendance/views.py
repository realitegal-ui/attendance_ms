from django.views.generic import ListView, DetailView, CreateView, UpdateView
from .models import Attendance, AttendanceRecord
from .forms import AttendanceCreationForm, AttendanceRecordCreationForm
from django.urls import reverse_lazy


class AttendanceListView(ListView):
    """All attendance objects"""
    model = Attendance
    template_name = 'attendance/attendance_list.html'

    def get_queryset(self):
        """Override to filter by the current term"""
        self.queryset = super().get_queryset()
        return self.queryset.filter(term__is_current=True)

class AttendanceDetailView(DetailView):
    """An Attendance object"""
    model = Attendance
    template_name = 'attendance/detail.html'

class AttendanceCreateView(CreateView):
    model = Attendance
    template_name = 'attendance/create.html'
    form_class = AttendanceCreationForm
    success_url = reverse_lazy('attendance')

class AttendanceRecordView(ListView):
    model = AttendanceRecord
    template_name = 'attendance/records.html'
    context_object_name = 'records'
    def get_queryset(self):
        return super().get_queryset().filter(attendance__term__is_current=True)

class AttendanceRecordDetailView(DetailView):
    model = AttendanceRecord
    template_name = 'attendance/record_detail.html'
    context_object_name = 'record'

class AttendanceRecordCreateView(CreateView):
    model = AttendanceRecord
    template_name = 'attendance/create_record.html'
    form_class = AttendanceRecordCreationForm
    success_url = reverse_lazy('attendance-records')

