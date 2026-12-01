from django.db import models

# Create your models here.
class Event(models.Model):
    created_by = models.ForeignKey('accounts.User', on_delete=models.PROTECT, related_name='events_created')
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    status = models.CharField(max_length=20, choices=[('scheduled', 'Scheduled'), ('active', 'Active'), 
                                                      ('completed', 'Completed'), ('cancelled', 'Cancelled')],
                                                        default='scheduled')

    def __str__(self):
                return self.title