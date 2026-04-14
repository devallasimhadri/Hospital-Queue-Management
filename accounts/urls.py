from django.urls import path
from . import views

urlpatterns = [
    # HTML Views
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # DRF API Views
    path('api/users/', views.UserListAPI.as_view(), name='api-user-list'),
    path('api/register/', views.RegisterAPI.as_view(), name='api-register'),
]
