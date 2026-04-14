from rest_framework import generics, permissions
from accounts.models import User
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Appointment
from .serializers import AppointmentSerializer, AppointmentCreateSerializer
from .models import Department, DoctorProfile
from .serializers import DepartmentSerializer, DoctorProfileSerializer

from django.shortcuts import get_object_or_404


# --- DRF API Views ---
class AppointmentListCreateAPI(generics.ListCreateAPIView):
    queryset = Appointment.objects.all().order_by("-created_at")
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        # Use different serializer for GET and POST
        if self.request.method == "POST":
            return AppointmentCreateSerializer
        return AppointmentSerializer


class AppointmentDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]

class DepartmentListAPI(generics.ListAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
class DepartmentDoctorsAPI(generics.ListAPIView):
    serializer_class = DoctorProfileSerializer

    def get_queryset(self):
        dept_id = self.kwargs['dept_id']
        return DoctorProfile.objects.filter(department_id=dept_id)
    
class DoctorListAPI(generics.ListAPIView):
    queryset = DoctorProfile.objects.all()
    serializer_class = DoctorProfileSerializer

def home(request):
    search_query = request.GET.get('q', '').strip()

    # Always fetch all departments
    departments = Department.objects.all()

    # Only fetch doctors if search query exists
    doctors = None
    if search_query:
        doctors = DoctorProfile.objects.filter(
            user__username__icontains=search_query
        ) | DoctorProfile.objects.filter(
            department__name__icontains=search_query
        )
        doctors = doctors.distinct()

        # Ensure available_days is iterable
        for doc in doctors:
            if not isinstance(doc.available_days, list):
                doc.available_days = []

    context = {
        'departments': departments,
        'doctors': doctors,
        'search_query': search_query
    }
    return render(request, 'home.html', context)


def department_doctors(request, dept_id):
    department = get_object_or_404(Department, id=dept_id)
    doctors = DoctorProfile.objects.filter(department=department)

    # Ensure available_days is iterable
    for doc in doctors:
        if not isinstance(doc.available_days, list):
            doc.available_days = []

    context = {
        'department': department,
        'doctors': doctors
    }
    return render(request, 'appointments/department_doctors.html', context)

def search_doctors(request):
    query = request.GET.get('q', '').strip()
    doctors = DoctorProfile.objects.none()  # Default empty queryset

    if query:
        doctors = (
            DoctorProfile.objects.filter(user__username__icontains=query) |
            DoctorProfile.objects.filter(department__name__icontains=query)
        ).distinct()

        for doc in doctors:
            if not isinstance(doc.available_days, list):
                doc.available_days = []

    context = {
        'doctors': doctors,
        'search_query': query,
    }
    return render(request, 'appointments/search_results.html', context)



@login_required
def book_appointment(request):
    doctors = User.objects.filter(role='doctor')

    if request.method == "POST":
        doctor_id = request.POST.get("doctor")
        date = request.POST.get("date")
        time = request.POST.get("time")
        reason = request.POST.get("reason")

        Appointment.objects.create(
            patient=request.user,
            doctor_id=doctor_id,
            date=date,
            time=time,
            reason=reason
        )
        return redirect("appointment-list")

    return render(request, "appointments/book.html", {"doctors": doctors})


@login_required
def appointment_list(request):
    if request.user.role == "doctor":
        appointments = Appointment.objects.filter(doctor=request.user).order_by("date", "time")
    else:
        appointments = Appointment.objects.filter(patient=request.user).order_by("date", "time")
    return render(request, "appointments/list.html", {"appointments": appointments})


@login_required
def update_status(request, appointment_id, status):
    appointment = Appointment.objects.get(id=appointment_id)
    if request.user.role in ["doctor", "staff"]:
        appointment.status = status
        appointment.save()
    return redirect("appointment-list")

@login_required
def doctor_dashboard(request):
    if request.user.role != 'doctor':
        return redirect('home')  # Only doctors can access

    appointments = Appointment.objects.filter(doctor=request.user).order_by('date', 'time')

    return render(request, "appointments/doctor-dashboard.html", {"appointments": appointments})
