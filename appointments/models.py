from django.db import models
from django.conf import settings
from django.utils import timezone
from accounts.models import User

User = settings.AUTH_USER_MODEL

class Appointment(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )

    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name="appointments")
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="doctor_appointments", limit_choices_to={'role': 'doctor'})
    date = models.DateField(default=timezone.now)
    time = models.TimeField(default=timezone.now)
    reason = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient} with {self.doctor} on {self.date} at {self.time}"



class Department(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField(blank=True)
    image=models.ImageField(upload_to='department/',blank=True,null=True)

    def __str__(self):
        return self.name
    
class DoctorProfile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,limit_choices_to={'role':'doctor'})
    department=models.ForeignKey(Department,on_delete=models.SET_NULL,null=True)
    available_days=models.JSONField(default=list)
 

    def __str__(self):
        return f"{self.user.username}-{self.department.name if self.department else 'No Dept'}"