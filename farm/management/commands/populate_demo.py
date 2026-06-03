from django.core.management.base import BaseCommand
from users.models import AgroUser
from farm.models import FarmerProfile, Farm, SoilData, YieldPrediction, IrrigationSchedule
from officer.models import DistrictAssignment, FarmerAlert
import random
from django.utils import timezone

class Command(BaseCommand):
    help = 'Populates the database with demo data for AgroTwin AI'

    def handle(self, *args, **kwargs):
        self.stdout.write('Deleting existing data...')
        AgroUser.objects.all().delete()
        
        self.stdout.write('Creating users...')
        # Admin
        admin = AgroUser.objects.create_superuser('admin@agrotwin.com', 'adminpass', full_name='System Admin')
        
        # Officer
        officer = AgroUser.objects.create_user('officer@agrotwin.com', 'officerpass', role=AgroUser.AGRI_OFFICER, full_name='Dr. Vikram, Agronomist')
        DistrictAssignment.objects.create(officer=officer, district_name='Coimbatore South')

        # Farmers
        farmer1 = AgroUser.objects.create_user('ramesh@demo.com', 'farmerpass', role=AgroUser.FARMER, full_name='Ramesh Kumar', phone_number='+919876543210')
        farmer2 = AgroUser.objects.create_user('suresh@demo.com', 'farmerpass', role=AgroUser.FARMER, full_name='Suresh M.', phone_number='+919876543110')
        
        profile1 = FarmerProfile.objects.create(user=farmer1, total_land_area=4.5, primary_crop='Wheat')
        profile2 = FarmerProfile.objects.create(user=farmer2, total_land_area=12.0, primary_crop='Corn')

        self.stdout.write('Creating farms and telemetry...')
        # Farm 1
        farm1 = Farm.objects.create(farmer=farmer1, name='East Plot', location_district='Coimbatore', area_size=4.5, current_crop='Wheat', planting_date=timezone.now().date())
        SoilData.objects.create(farm=farm1, moisture_level=35.0, temperature=30.0, nitrogen=40.0, phosphorus=20.0, potassium=30.0, ph_level=6.2)
        YieldPrediction.objects.create(farm=farm1, predicted_yield_tons=2.8, confidence_score=85.0, scenario_name='Drought Risk')
        
        # Farm 2
        farm2 = Farm.objects.create(farmer=farmer2, name='North Estate', location_district='Coimbatore', area_size=12.0, current_crop='Corn', planting_date=timezone.now().date())
        SoilData.objects.create(farm=farm2, moisture_level=80.0, temperature=28.0, nitrogen=85.0, phosphorus=60.0, potassium=55.0, ph_level=6.8)
        YieldPrediction.objects.create(farm=farm2, predicted_yield_tons=4.1, confidence_score=92.0, scenario_name='Optimal')

        # Alerts
        FarmerAlert.objects.create(officer=officer, farmer=farmer1, farm=farm1, alert_type='irrigation', severity='CRITICAL', message='Immediate irrigation required for Wheat.')
        FarmerAlert.objects.create(officer=officer, farmer=farmer2, farm=farm2, alert_type='pest', severity='WARNING', message='High humidity detected. Watch for pests.')

        self.stdout.write(self.style.SUCCESS('Successfully populated database with demo data.'))
        self.stdout.write('Test Accounts: admin@agrotwin.com | officer@agrotwin.com | ramesh@demo.com (pass: adminpass / officerpass / farmerpass)')
