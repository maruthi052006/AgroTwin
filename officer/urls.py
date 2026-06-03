from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/officer/', views.officer_dashboard, name='officer_dashboard'),
    path('officer/farms/', views.farms_list, name='farms_list'),
    path('officer/alerts/', views.alerts_management, name='alerts_management'),
    path('officer/irrigation/', views.officer_irrigation, name='officer_irrigation'),
]
