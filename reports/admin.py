from django.contrib import admin
from .models import Report

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ['reference_number', 'category', 'location', 'status', 'created_at']
    list_filter = ['status', 'category', 'created_at']
    search_fields = ['reference_number', 'location', 'description']
    readonly_fields = ['reference_number', 'created_at', 'updated_at']