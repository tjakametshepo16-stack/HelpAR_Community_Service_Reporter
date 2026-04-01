from django.urls import path
from . import views

urlpatterns = [
    path('submit/', views.submit_report, name='submit_report'),
    path('my/', views.my_reports, name='my_reports'),
    path('track/<int:report_id>/', views.track_report, name='track_report'),
]