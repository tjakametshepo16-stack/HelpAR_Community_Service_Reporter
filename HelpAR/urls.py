from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render
from django.conf import settings
from django.conf.urls.static import static

def home(request):
    from reports.models import Report
    recent_reports = Report.objects.all()[:5]
    return render(request, 'home.html', {'recent_reports': recent_reports})

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('reports/', include('reports.urls')),
    path('community/', include('community.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)