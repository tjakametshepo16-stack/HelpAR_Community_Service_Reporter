from django.shortcuts import render
from reports.models import Report

def community_feed(request):
    reports = Report.objects.all().order_by('-created_at')
    stats = {
        'total': reports.count(),
        'submitted': reports.filter(status='submitted').count(),
        'in_progress': reports.filter(status='in_progress').count(),
        'resolved': reports.filter(status='resolved').count(),
    }
    return render(request, 'community_feed.html', {
        'reports': reports,
        'stats': stats,
    })