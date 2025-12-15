from django.db import models
from user . models import *

class complaints_tbl(models.Model):
    CATEGORY_CHOICES = [
        ('Submitted', 'Submitted'),
        ('In Progress', 'In Progress'),
        ('Under Review', 'Under Review'),
        ('Resolved', 'Resolved'),
        ('Rejected', 'Rejected')
    ]
    user = models.ForeignKey(user_tbl, on_delete=models.CASCADE)
    complaint_subject = models.CharField(max_length=100)
    complaint_details = models.CharField(max_length=1000)
    complaint_files = models.FileField(upload_to='complaint_files', null=True, blank=True)
    complaint_status = models.CharField(choices=CATEGORY_CHOICES, default='Submitted', max_length=20)