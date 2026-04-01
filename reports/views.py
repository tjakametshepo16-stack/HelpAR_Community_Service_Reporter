from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Report
from .forms import ReportForm

def submit_report(request):
    form = ReportForm(request.POST or None)
    if form.is_valid():
        report = form.save()
        messages.success(request, f'Report #{report.id} submitted successfully!')
        return redirect('track_report', report_id=report.id)
    return render(request, 'submit_report.html', {'form': form, 'title': 'Submit Report'})

def my_reports(request):
    reports = Report.objects.all()
    return render(request, 'my_reports.html', {'reports': reports, 'title': 'My Reports'})

def track_report(request, report_id):
    report = get_object_or_404(Report, id=report_id)
    return render(request, 'track_report.html', {'report': report, 'title': 'Track Report'})