from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from .models import Report

def home(request):
    reports = Report.objects.all()
    stats = {
        'total': reports.count(),
        'resolved': reports.filter(status='resolved').count(),
        'in_progress': reports.filter(status='in_progress').count(),
    }
    recent_reports = reports.order_by('-created_at')[:5]
    
    return render(request, 'home.html', {
        'stats': stats,
        'recent_reports': recent_reports,
    })

def submit_report(request):
    if request.method == 'POST':
        category = request.POST.get('category')
        location = request.POST.get('location')
        description = request.POST.get('description')
        
        if category and location and description:
            report = Report.objects.create(
                category=category,
                location=location,
                description=description
            )
            messages.success(request, f'Report submitted successfully! Reference: {report.reference_number}')
            return redirect('my_reports')
        else:
            messages.error(request, 'Please fill in all required fields')
    
    return render(request, 'submit_report.html')

def my_reports(request):
    reports = Report.objects.all().order_by('-created_at')
    return render(request, 'my_reports.html', {'reports': reports})

def track_report(request, report_id):
    report = get_object_or_404(Report, id=report_id)
    return render(request, 'track_report.html', {'report': report})

def update_report_status(request, report_id):
    if request.method == 'POST':
        report = get_object_or_404(Report, id=report_id)
        new_status = request.POST.get('status')
        if new_status in ['submitted', 'in_progress', 'resolved']:
            report.status = new_status
            report.save()
            messages.success(request, f'Report {report.reference_number} status updated to {new_status}')
    return redirect('my_reports')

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

def get_reports_api(request):
    """API endpoint for JSON data"""
    reports = Report.objects.all().values('id', 'category', 'location', 'description', 'status', 'created_at')
    return JsonResponse(list(reports), safe=False)