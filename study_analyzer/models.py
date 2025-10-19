from django.db import models

# Create your models here.
class AbuseLog(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True) # <-- ADD THIS
    subject = models.CharField(max_length=100, blank=True, null=True) # <-- ADD THIS
    ip_address = models.GenericIPAddressField()
    user_agent = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    reason = models.CharField(max_length=255)
    request_path = models.CharField(max_length=255)
    form_data = models.TextField(blank=True, null=True)

    def __str__(self):
        return f'{self.ip_address} ({self.name}) flagged for {self.reason}'