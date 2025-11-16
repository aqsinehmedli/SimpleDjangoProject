from django.db import models
from django.contrib.auth.models import User
class Task(models.Model):
    Priority_low = 'low'
    Priority_medium = 'medium'
    Priority_high = 'high'

    Priority_Choice = [
        (Priority_low,'Low'),
        (Priority_medium,'Medium'),
        (Priority_high,'High')
    ]
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='tasks'
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_completed = models.BooleanField(default=False)
    priority = models.CharField(max_length=10,choices=Priority_Choice,default=Priority_medium)
    due_date = models.DateField(null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    

    def __str__(self):
        return super().__str__()