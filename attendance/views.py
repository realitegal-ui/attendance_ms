from django.views.generic import (ListView, DetailView, CreateView, UpdateView,
                                  DeleteView)
from .models import Attendance, AttendanceRecord
from .forms import (AttendanceCreationForm, AttendanceChangeForm, 
                    AttendanceRecordCreationForm, AttendanceRecordChangeForm)
from django.urls import reverse_lazy


class AttendanceListView(ListView):
    """All attendance objects"""
    model = Attendance
    template_name = 'attendance/attendance_list.html'

    def get_queryset(self):
        """Override to filter by the current term"""
        query_set = super().get_queryset().all()
        if self.request.user.is_superuser:
            return query_set
        return query_set.filter(term__is_current=True)

class AttendanceDetailView(DetailView):
    """An Attendance object"""
    model = Attendance
    template_name = 'attendance/detail.html'

    def get_queryset(self):
            """Override to filter by the current term"""
            query_set = super().get_queryset().all()
            if self.request.user.is_superuser:
                return query_set
            return query_set.filter(term__is_current=True)
    
class AttendanceCreateView(CreateView):
    model = Attendance
    template_name = 'attendance/create.html'
    form_class = AttendanceCreationForm
    success_url = reverse_lazy('attendance')

class AttendanceUpdateView(UpdateView):
    model = Attendance
    template_name = 'attendance/update.html'
    form_class = AttendanceChangeForm
    success_url = reverse_lazy('attendance')

    def get_queryset(self):
            """Override to filter by the current term"""
            query_set = super().get_queryset().all()
            if self.request.user.is_superuser:
                return query_set
            return query_set.filter(term__is_current=True)
    
class AttendanceDeleteView(DeleteView):
     model = Attendance
     template_name = 'attendance/delete.html'
     success_url = reverse_lazy('attendance')
     
     def get_queryset(self):
             """Override to filter by the current term"""
             query_set = super().get_queryset().all()
             if self.request.user.is_superuser:
                 return query_set
             return query_set.filter(term__is_current=True)

class AttendanceRecordView(ListView):
    model = AttendanceRecord
    template_name = 'attendance/records.html'
    context_object_name = 'records'

    def get_queryset(self):
            """Override to filter by the current term"""
            query_set = super().get_queryset().all()
            if self.request.user.is_superuser:
                return query_set
            return query_set.filter(attendance__term__is_current=True)
    
class AttendanceRecordDetailView(DetailView):
    model = AttendanceRecord
    template_name = 'attendance/record_detail.html'
    context_object_name = 'record'

    def get_queryset(self):
            """Override to filter by the current term"""
            query_set = super().get_queryset().all()
            if self.request.user.is_superuser:
                return query_set
            return query_set.filter(attendance__term__is_current=True)
    
class AttendanceRecordCreateView(CreateView):
    model = AttendanceRecord
    template_name = 'attendance/create_record.html'
    form_class = AttendanceRecordCreationForm
    success_url = reverse_lazy('attendance-records')

class AttendanceRecordUpdateView(UpdateView):
    model = AttendanceRecord
    template_name = 'attendance/record-update.html'
    form_class = AttendanceRecordChangeForm
    success_url = reverse_lazy('attendance-records')

    def get_queryset(self):
            """Override to filter by the current term"""
            query_set = super().get_queryset().all()
            if self.request.user.is_superuser:
                return query_set
            return query_set.filter(attendance__term__is_current=True)
    
class AttendanceRecordDeleteView(DeleteView):
     model = AttendanceRecord
     template_name = 'attendance/record-delete.html'
     success_url = reverse_lazy('attendance-records')
     context_object_name = 'record'
     
     def get_queryset(self):
             """Override to filter by the current term"""
             query_set = super().get_queryset().all()
             if self.request.user.is_superuser:
                 return query_set
             return query_set.filter(attendance__term__is_current=True)
     

