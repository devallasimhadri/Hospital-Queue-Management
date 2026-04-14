

# Register your models here.
from django.contrib import admin
from .models import Appointment
from .models import Department, DoctorProfile

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'date', 'time', 'status', 'created_at')
    list_filter = ('status', 'date', 'doctor')
    search_fields = ('patient__username', 'doctor__username')
    actions = ['mark_completed', 'mark_in_progress']

    def mark_completed(self, request, queryset):
        queryset.update(status='completed')
    mark_completed.short_description = "Mark selected appointments as Completed"

    def mark_in_progress(self, request, queryset):
        queryset.update(status='in_progress')
    mark_in_progress.short_description = "Mark selected appointments as In Progress"


admin.site.register(Department)
admin.site.register(DoctorProfile)