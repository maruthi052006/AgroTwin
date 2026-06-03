from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from users.decorators import farmer_required
from .models import Farm, SoilData, YieldPrediction, IrrigationSchedule, ClimateScenario

@login_required
@farmer_required
def farmer_dashboard(request):
    farms = request.user.farms.all()
    primary_farm = farms.first()
    
    soil_latest = None
    yield_predictions = []
    
    if primary_farm:
        soil_latest = primary_farm.soil_data.order_by('-timestamp').first()
        yield_data = primary_farm.yield_predictions.order_by('prediction_date')[:12]
        yield_predictions = [float(p.predicted_yield_kg) for p in yield_data]
        
    context = {
        'farms': farms,
        'primary_farm': primary_farm,
        'soil_latest': soil_latest,
        'yield_predictions': yield_predictions,
    }
    return render(request, 'dashboard/farmer.html', context)

@login_required
@farmer_required
def yield_forecast(request):
    primary_farm = request.user.farms.first()
    
    yield_predictions = []
    soil_latest = None
    if primary_farm:
        yield_data = primary_farm.yield_predictions.order_by('prediction_date')[:12]
        yield_predictions = [float(p.predicted_yield_kg) for p in yield_data]
        soil_latest = primary_farm.soil_data.order_by('-timestamp').first()

    context = {
        'primary_farm': primary_farm,
        'yield_predictions': yield_predictions,
        'soil_latest': soil_latest,
    }
    return render(request, 'farm/yield_forecast.html', context)

@login_required
@farmer_required
def smart_irrigation(request):
    primary_farm = request.user.farms.first()
    soil_latest = None
    if primary_farm:
        soil_latest = primary_farm.soil_data.order_by('-timestamp').first()
    
    context = {
        'primary_farm': primary_farm,
        'soil_latest': soil_latest,
    }
    return render(request, 'farm/irrigation.html', context)

@login_required
@farmer_required
def twin_simulator(request):
    primary_farm = request.user.farms.first()
    
    twin_data = None
    if primary_farm and primary_farm.seeding_date:
        from datetime import date
        days_passed = (date.today() - primary_farm.seeding_date).days
        
        # Simple growth model logic
        if primary_farm.crop_type.lower() == 'corn':
            max_height = 250 # cm
            maturity_days = 120
        else:
            max_height = 100
            maturity_days = 90
            
        progress = min(days_passed / maturity_days, 1.0)
        current_height = max_height * (progress ** 2) # Exponential-ish growth
        
        # Calculate health based on latest soil
        soil = primary_farm.soil_data.order_by('-timestamp').first()
        health_score = 95 # base
        if soil:
            if soil.moisture_level < 40 or soil.moisture_level > 80:
                health_score -= 15
            if soil.nitrogen < 30:
                health_score -= 10
        
        twin_data = {
            'days_since_seeding': days_passed,
            'growth_progress_pct': round(progress * 100, 1),
            'predicted_height_cm': round(current_height, 1),
            'health_score': health_score,
            'maturity_days': maturity_days,
            'current_stage': primary_farm.growth_stage
        }

    context = {
        'primary_farm': primary_farm,
        'twin_data': twin_data
    }
    return render(request, 'farm/simulator.html', context)

@login_required
@farmer_required
def seed_crop(request):
    if request.method == 'POST':
        primary_farm = request.user.farms.first()
        if primary_farm:
            primary_farm.crop_type = request.POST.get('crop_type')
            primary_farm.seeding_date = request.POST.get('seeding_date')
            primary_farm.save()
            from django.contrib import messages
            messages.success(request, f"Successfully seeded {primary_farm.crop_type}! Twin simulator updated.")
    return redirect('farmer_dashboard')

@login_required
@farmer_required
def climate_analytics(request):
    primary_farm = request.user.farms.first()
    context = {'primary_farm': primary_farm}
    return render(request, 'farm/climate.html', context)

@login_required
@farmer_required
def ai_assistant(request):
    primary_farm = request.user.farms.first()
    context = {'primary_farm': primary_farm}
    return render(request, 'farm/ai_chatbot.html', context)
