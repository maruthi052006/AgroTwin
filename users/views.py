from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import AgroUser, DirectMessage
from farm.models import FarmerProfile
from django.core.mail import send_mail
from django.conf import settings

def home_view(request):
    """
    Renders the futuristic landing page.
    """
    return render(request, 'landing_page.html')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dispatch_dashboard')
    
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        user = authenticate(request, email=email, password=password)
        if user is not None:
            login(request, user)
            return redirect('dispatch_dashboard')
        else:
            messages.error(request, 'Invalid email or password.')
    
    return render(request, 'accounts/login.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dispatch_dashboard')
        
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        role = request.POST.get('role')
        location = request.POST.get('location')  # Actually prompt says location/district
        state = request.POST.get('state')      # Prompt says State
        language_preference = request.POST.get('language_preference')
        farm_size = request.POST.get('farm_size')
        
        if AgroUser.objects.filter(email=email).exists():
            return render(request, 'accounts/register.html', {'error': 'Email already exists.'})
            
        # For simplicity storing BOTH state+location into location field if possible, 
        # or just store district into location.
        combined_location = f"{location}, {state}" if state else location
        
        user = AgroUser.objects.create_user(
            email=email,
            password=password,
            full_name=full_name,
            phone_number=phone_number,
            role=role,
            location=combined_location,
            language_preference=language_preference
        )
        
        if role == 'FARMER':
            FarmerProfile.objects.create(
                user=user,
                farm_size_hectares=float(farm_size) if farm_size else None
            )
            
        try:
            send_mail(
                'Welcome to AgroTwin AI',
                f'Hello {full_name},\n\nYour account has been created successfully. Welcome to the Climate-Smart Farming Platform!',
                settings.EMAIL_HOST_USER,
                [email],
                fail_silently=True,
            )
        except Exception as e:
            pass # Ignore if email not configured locally
            
        messages.success(request, 'Account created successfully. Please login.')
        return redirect('login')
        
    return render(request, 'accounts/register.html')

def logout_view(request):
    logout(request)
    messages.info(request, "Goodbye! You have been successfully logged out.")
    return redirect('login')
    
def dispatch_dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')
        
    role = request.user.role
    if role == 'FARMER':
        return redirect('farmer_dashboard')
    elif role == 'AGRI_OFFICER':
        return redirect('officer_dashboard')
    elif role == 'ADMIN':
        return redirect('admin_dashboard')
    else:
        return redirect('login')

def forgot_password_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        # Here we would normally plug in Django's PasswordResetForm
        messages.success(request, 'If an account with that email exists, a password reset link has been sent to your email.')
        return redirect('login')
    return render(request, 'accounts/forgot_password.html')

@login_required
def messages_channel_list(request):
    # Get all users the current user has chatted with
    sent_msgs = DirectMessage.objects.filter(sender=request.user).values_list('receiver', flat=True)
    recv_msgs = DirectMessage.objects.filter(receiver=request.user).values_list('sender', flat=True)
    chatted_user_ids = set(list(sent_msgs) + list(recv_msgs))
    
    # Also fetch users they might want to chat with based on role
    available_users = []
    if request.user.role == 'FARMER':
        # Farmers can chat with Agri Officers in their district if they are assigned, or just get a list of officers
        # For simplicity, we just show officers
        available_users = AgroUser.objects.filter(role='AGRI_OFFICER')
    elif request.user.role == 'AGRI_OFFICER':
        # Officers can chat with farmers in their district. We will just list all farmers for simplicity.
        available_users = AgroUser.objects.filter(role='FARMER')

    chatted_users = AgroUser.objects.filter(id__in=chatted_user_ids)
    
    context = {
        'chatted_users': chatted_users,
        'available_users': available_users,
    }
    return render(request, 'users/messages_list.html', context)

@login_required
def message_detail_view(request, user_id):
    other_user = AgroUser.objects.get(id=user_id)
    
    if request.method == 'POST':
        content = request.POST.get('content', '')
        image = request.FILES.get('image')
        voice_note = request.FILES.get('voice_note')
        document = request.FILES.get('document')
        
        if content or image or voice_note or document:
            DirectMessage.objects.create(
                sender=request.user,
                receiver=other_user,
                content=content,
                image=image,
                voice_note=voice_note,
                document=document
            )
            return redirect('message_detail', user_id=user_id)
            
    messages_list = DirectMessage.objects.filter(
        Q(sender=request.user, receiver=other_user) | 
        Q(sender=other_user, receiver=request.user)
    ).order_by('timestamp')
    
    context = {
        'other_user': other_user,
        'chat_messages': messages_list
    }
    return render(request, 'users/message_detail.html', context)
