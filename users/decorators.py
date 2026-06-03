from django.shortcuts import redirect
from django.core.exceptions import PermissionDenied

def farmer_required(view_func):
    def wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if request.user.role != 'FARMER':
            raise PermissionDenied
        return view_func(request, *args, **kwargs)
    return wrapped

def agri_officer_required(view_func):
    def wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if request.user.role != 'AGRI_OFFICER':
            raise PermissionDenied
        return view_func(request, *args, **kwargs)
    return wrapped

def admin_required(view_func):
    def wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if request.user.role != 'ADMIN':
            raise PermissionDenied
        return view_func(request, *args, **kwargs)
    return wrapped
