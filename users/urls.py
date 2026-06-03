from django.urls import path
from . import views, admin_views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('forgot-password/', views.forgot_password_view, name='forgot_password'),
    path('dashboard/', views.dispatch_dashboard, name='dispatch_dashboard'),
    
    # Admin URLs
    path('admin/dashboard/', admin_views.admin_dashboard, name='admin_dashboard'),
    path('admin/users/', admin_views.user_management, name='user_management'),
    path('admin/settings/', admin_views.system_settings, name='system_settings'),

    # Messages
    path('messages/', views.messages_channel_list, name='messages'),
    path('messages/<int:user_id>/', views.message_detail_view, name='message_detail'),
]
