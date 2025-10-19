from django.contrib import admin
from .models import AbuseLog

@admin.register(AbuseLog)
class AbuseLogAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'name', 'subject', 'ip_address', 'reason')
    list_filter = ('reason', 'timestamp')
    search_fields = ('name', 'subject', 'ip_address')