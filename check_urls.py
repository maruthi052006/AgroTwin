import os
import django
from django.test import Client
from django.urls import get_resolver

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "agrotwin.settings")
django.setup()

client = Client()

urls = [
    '/accounts/login/',
    '/accounts/register/',
    '/accounts/logout/',
    '/accounts/forgot-password/',
]

print("Checking URLs...")
for url in urls:
    response = client.get(url)
    print(f"{url} - {response.status_code}")
