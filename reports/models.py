from django.db import models
from django.utils import timezone

class Report(models.Model):
    CATEGORY_CHOICES = [
        ('Water', 'Water Supply'),
        ('Road', 'Road Infrastructure'),
        ('Electricity', 'Electricity'),
        ('Sanitation', 'Sanitation'),
        ('Security', 'Security'),
    ]
    
    STATUS_CHOICES = [
        ('Submitted', 'Submitted'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
        ('Rejected', 'Rejected'),
    ]
    
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    location = models.CharField(max_length=100, help_text="Enter location address")
    description = models.TextField(blank=True, help_text="Describe the issue in detail")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Submitted')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.category} - {self.location[:30]}"