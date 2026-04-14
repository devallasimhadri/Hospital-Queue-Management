from rest_framework import serializers
from .models import Appointment,Department,DoctorProfile
from accounts.serializers import UserSerializer

class AppointmentSerializer(serializers.ModelSerializer):
    # Show usernames directly (more user-friendly)
    patient_name = serializers.CharField(source="patient.username", read_only=True)
    doctor_name = serializers.CharField(source="doctor.username", read_only=True)

    class Meta:
        model = Appointment
        fields = [
            "id",
            "patient",
            "patient_name",
            "doctor",
            "doctor_name",
            "date",
            "time",
            "reason",
            "status",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]

class AppointmentCreateSerializer(serializers.ModelSerializer):
    """
    Used only for creating/updating appointments.
    Requires patient + doctor IDs instead of nested user data.
    """

    class Meta:
        model = Appointment
        fields = ["patient", "doctor", "date", "time", "reason"]

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model= Department
        fields=['id','name','descriptions','image']

class DoctorProfileSerializer(serializers.ModelSerializer):
    user= UserSerializer(read_only=True)
    department=DepartmentSerializer(read_only=True)

    class Meta:
        model=DoctorProfile
        fields=['id','user','department','available_days']
