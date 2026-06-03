from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _
from .managers import CustomUserManager

class AgroUser(AbstractUser):
    FARMER = 'FARMER'
    AGRI_OFFICER = 'AGRI_OFFICER'
    ADMIN = 'ADMIN'

    ROLE_CHOICES = (
        (FARMER, 'Farmer'),
        (AGRI_OFFICER, 'Agricultural Officer'),
        (ADMIN, 'Admin'),
    )

    LANG_CHOICES = (
        ('Tamil', 'Tamil'),
        ('Telugu', 'Telugu'),
        ('Kannada', 'Kannada'),
        ('Hindi', 'Hindi'),
        ('English', 'English'),
    )

    username = None # Remove username field
    email = models.EmailField(_('email address'), unique=True)
    full_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='FARMER')
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)
    language_preference = models.CharField(max_length=20, choices=LANG_CHOICES, default='English')
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    last_login_ip = models.GenericIPAddressField(blank=True, null=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['full_name', 'role']

    objects = CustomUserManager()

    def __str__(self):
        return f"{self.email} - {self.role}"

class DirectMessage(models.Model):
    sender = models.ForeignKey(AgroUser, on_delete=models.CASCADE, related_name='sent_messages')
    receiver = models.ForeignKey(AgroUser, on_delete=models.CASCADE, related_name='received_messages')
    content = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='message_images/', blank=True, null=True)
    voice_note = models.FileField(upload_to='message_audio/', blank=True, null=True)
    document = models.FileField(upload_to='message_docs/', blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"Msg from {self.sender.full_name} to {self.receiver.full_name}"
