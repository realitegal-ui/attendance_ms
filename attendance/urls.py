from django.urls import path
from .views import (
    AttendanceListView, AttendanceDetailView, AttendanceCreateView,
    AttendanceRecordView, AttendanceRecordDetailView, AttendanceRecordCreateView
)


urlpatterns = [
    path('attendance/', AttendanceListView.as_view(), name='attendance'),
    path('attendance/<int:pk>/', AttendanceDetailView.as_view(), name='attendance-detail'),
    path('attendance/create/', AttendanceCreateView.as_view(), name='attendance-create'),
    path('records/', AttendanceRecordView.as_view(), name='attendance-records'),
    path('records/<int:pk>/', AttendanceRecordDetailView.as_view(), name='record-detail'),
    path('record/create/', AttendanceRecordCreateView.as_view(), name='record-create'),
]
