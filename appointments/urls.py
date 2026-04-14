#from django.urls import path
#from . import views

#urlpatterns = [
    # API endpoints
 #   path('api/appointments/', views.AppointmentListCreateAPI.as_view(), name="api-appointment-list"),
# path('api/appointments/<int:pk>/', views.AppointmentDetailAPI.as_view(), name="api-appointment-detail"),

    # HTML views
 #   path('book/', views.book_appointment, name="book-appointment"),
  #  path('list/', views.appointment_list, name="appointment-list"),
   # path('doctor/dashboard/', views.doctor_dashboard, name='doctor-dashboard'),
   # path('update/<int:appointment_id>/<str:status>/', views.update_status, name="update-status"),
#]
from django.urls import path
from . import views

urlpatterns = [
    # API endpoints
    path('api/appointments/', views.AppointmentListCreateAPI.as_view(), name="api-appointment-list"),
    path('api/appointments/<int:pk>/', views.AppointmentDetailAPI.as_view(), name="api-appointment-detail"),

    # HTML views
    path('', views.home, name='home'),  # Home page
    path('departments/<int:dept_id>/', views.department_doctors, name='department-doctors'),  # Doctors by department
    path('search/', views.search_doctors, name='search-doctors'),  # Search results

    path('book/', views.book_appointment, name="book-appointment"),
    path('list/', views.appointment_list, name="appointment-list"),
    path('doctor/dashboard/', views.doctor_dashboard, name='doctor-dashboard'),
    path('update/<int:appointment_id>/<str:status>/', views.update_status, name="update-status"),
]
