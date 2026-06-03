from django.urls import path
from . import views

urlpatterns = [
    path('predict-yield/', views.predict_yield, name='api_predict_yield'),
    path('recommend-irrigation/', views.recommend_irrigation, name='api_recommend_irrigation'),
    path('run-simulation/', views.run_simulation, name='api_run_simulation'),
    path('climate-advisory/', views.climate_advisory, name='api_climate_advisory'),
    path('weather/', views.get_weather, name='api_weather'),
    path('send-alert/', views.send_alert, name='api_send_alert'),
    path('ai-chat/', views.ai_chat, name='api_ai_chat'),
]
