from django import forms
from .models import Report

class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ['category', 'location', 'description']
        widgets = {
            'category': forms.Select(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 123 Main Street'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Please describe the issue in detail...'}),
        }
        labels = {
            'category': 'Issue Category',
            'location': 'Location',
            'description': 'Description',
        }