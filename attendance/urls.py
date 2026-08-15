from django.urls import path

from .views import (
    AttendanceListView, AttendanceDetailView, AttendanceCreateView,
    AttendanceUpdateView, AttendanceDeleteView, AttendanceRecordView, 
    AttendanceRecordDetailView, AttendanceRecordCreateView, 
    AttendanceRecordUpdateView, AttendanceRecordDeleteView
)


urlpatterns = [
    path('attendance/', AttendanceListView.as_view(), name='attendance'),
    path('attendance/<int:pk>/', AttendanceDetailView.as_view(), name='attendance-detail'),
    path('attendance/create/', AttendanceCreateView.as_view(), name='attendance-create'),
    path('attendance/update/<int:pk>/', AttendanceUpdateView.as_view(), name='attendance-update'),
    path('attendance/delete/<int:pk>/', AttendanceDeleteView.as_view(), name='attendance-delete'),
    path('records/', AttendanceRecordView.as_view(), name='attendance-records'),
    path('records/<int:pk>/', AttendanceRecordDetailView.as_view(), name='record-detail'),
    path('record/create/', AttendanceRecordCreateView.as_view(), name='record-create'),
    path('records/update/<int:pk>/', AttendanceRecordUpdateView.as_view(), name='record-update'),
    path('records/delete/<int:pk>/', AttendanceRecordDeleteView.as_view(), name='record-delete'),
]

