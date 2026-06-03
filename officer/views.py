from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from users.decorators import agri_officer_required
from .models import DistrictAssignment, FarmerAlert, OfficerReport
from farm.models import Farm, YieldPrediction

@login_required
@agri_officer_required
def officer_dashboard(request):
    assignment = request.user.district_assignments.first()
    if assignment:
        district = assignment.district_name
        # Get farms in this district
        farms = Farm.objects.filter(location_district__icontains=district)
    else:
        district = "Unassigned"
        farms = Farm.objects.none()

    # Get active alerts
    active_alerts = FarmerAlert.objects.filter(officer=request.user).order_by('-created_at')[:5]

    # Calculate average yield from predictions in this district
    district_yields = [float(p.predicted_yield_kg) for p in YieldPrediction.objects.filter(farm__in=farms)[:10]]
    if not district_yields:
        district_yields = [3.8, 3.2, 4.1, 2.9, 4.5] # fallback to mock defaults if none in DB
    
    avg_yield = sum(district_yields) / len(district_yields) if district_yields else 0

    context = {
        'district': district,
        'farms_count': farms.count(),
        'active_alerts': active_alerts,
        'farms': farms[:5], # preview
        'avg_yield': round(avg_yield, 2),
        'district_yield_data': district_yields[:5],
    }
    return render(request, 'dashboard/officer.html', context)

@login_required
@agri_officer_required
def farms_list(request):
    assignment = request.user.district_assignments.first()
    if assignment:
        farms = Farm.objects.filter(location_district__icontains=assignment.district_name)
    else:
        farms = Farm.objects.none()
    
    context = {
        'farms': farms
    }
    return render(request, 'officer/farms_list.html', context)

@login_required
@agri_officer_required
def alerts_management(request):
    alerts = FarmerAlert.objects.filter(officer=request.user).order_by('-created_at')
    context = {
        'alerts': alerts
    }
    return render(request, 'officer/alerts.html', context)

@login_required
@agri_officer_required
def officer_irrigation(request):
    assignment = request.user.district_assignments.first()
    if assignment:
        farms = Farm.objects.filter(location_district__icontains=assignment.district_name)
    else:
        farms = Farm.objects.none()
    context = {
        'farms': farms
    }
    return render(request, 'officer/irrigation.html', context)
