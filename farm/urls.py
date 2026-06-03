from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/farmer/', views.farmer_dashboard, name='farmer_dashboard'),
    path('farm/yield-forecast/', views.yield_forecast, name='yield_forecast'),
    path('farm/irrigation/', views.smart_irrigation, name='irrigation'),
    path('farm/simulator/', views.twin_simulator, name='simulator'),
    path('farm/climate/', views.climate_analytics, name='climate'),
    path('farm/seed/', views.seed_crop, name='seed_crop'),
    path('farm/ai-assistant/', views.ai_assistant, name='ai_assistant'),
]
