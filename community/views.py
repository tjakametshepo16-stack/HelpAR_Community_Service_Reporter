from django.shortcuts import render
from reports.models import Report
from django.db.models import Count

def community_feed(request):
    reports = Report.objects.all()
    stats = {
        'total': reports.count(),
        'submitted': reports.filter(status='Submitted').count(),
        'in_progress': reports.filter(status='In Progress').count(),
        'resolved': reports.filter(status='Resolved').count(),
    }
    
    categories = Report.objects.values('category').annotate(
        count=Count('category')
    ).order_by('-count')
    
    return render(request, 'community_feed.html', {
        'reports': reports,
        'stats': stats,
        'categories': categories,
        'title': 'Community Feed'
    })