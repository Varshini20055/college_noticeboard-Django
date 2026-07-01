from django.db import models
from django.contrib.auth.models import User

class Notice(models.Model):
    CATEGORY_CHOICES = [
        ('Exam', 'Exam'),
        ('Placement', 'Placement'),
        ('Cultural', 'Cultural'),
        ('General', 'General'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    