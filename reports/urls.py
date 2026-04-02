from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('reports/submit/', views.submit_report, name='submit_report'),
    path('reports/my/', views.my_reports, name='my_reports'),
    path('reports/track/<uuid:report_id>/', views.track_report, name='track_report'),
    path('reports/update/<uuid:report_id>/', views.update_report_status, name='update_status'),
    path('api/reports/', views.get_reports_api, name='api_reports'),
]