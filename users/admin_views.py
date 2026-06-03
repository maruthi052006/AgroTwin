from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .decorators import admin_required
from .models import AgroUser
from django.http import JsonResponse
import json

@login_required
@admin_required
def admin_dashboard(request):
    users_count = AgroUser.objects.count()
    farmers = AgroUser.objects.filter(role=AgroUser.FARMER).count()
    officers = AgroUser.objects.filter(role=AgroUser.AGRI_OFFICER).count()
    
    context = {
        'users_count': users_count,
        'farmers': farmers,
        'officers': officers,
    }
    return render(request, 'dashboard/admin.html', context)

@login_required
@admin_required
def user_management(request):
    users = AgroUser.objects.all().order_by('-date_joined')
    if request.method == "POST" and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        try:
            data = json.loads(request.body)
            user_id = data.get('user_id')
            new_role = data.get('role')
            user_to_update = AgroUser.objects.get(id=user_id)
            if new_role in [choice[0] for choice in AgroUser.ROLE_CHOICES]:
                user_to_update.role = new_role
                user_to_update.save()
                return JsonResponse({'status': 'success', 'message': f'Role updated to {new_role}'})
            return JsonResponse({'status': 'error', 'message': 'Invalid role'}, status=400)
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)

    context = {'users_list': users}
    return render(request, 'admin/user_management.html', context)

@login_required
@admin_required
def system_settings(request):
    # This would typically read from DB-backed settings or .env manager
    context = {}
    return render(request, 'admin/settings.html', context)
