from django.db import models
from django.conf import settings

class FarmerProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='farmer_profile')
    farm_size_hectares = models.FloatField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.full_name} - Profile"

class Farm(models.Model):
    farmer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='farms')
    name = models.CharField(max_length=255)
    location_state = models.CharField(max_length=255)
    location_district = models.CharField(max_length=255)
    crop_type = models.CharField(max_length=255)
    growth_stage = models.CharField(max_length=255, default='Vegetative')
    area_hectares = models.FloatField()
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    seeding_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class SoilData(models.Model):
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='soil_data')
    timestamp = models.DateTimeField(auto_now_add=True)
    moisture_level = models.FloatField(help_text="Percentage")
    nitrogen = models.FloatField()
    phosphorus = models.FloatField()
    potassium = models.FloatField()
    ph_level = models.FloatField()

    def __str__(self):
        return f"SoilData for {self.farm.name} on {self.timestamp.strftime('%Y-%m-%d')}"

class YieldPrediction(models.Model):
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='yield_predictions')
    prediction_date = models.DateTimeField(auto_now_add=True)
    predicted_yield_kg = models.FloatField()
    confidence_score = models.FloatField(help_text="Percentage")
    ai_insights = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Prediction for {self.farm.name} - {self.predicted_yield_kg}kg"

class IrrigationSchedule(models.Model):
    STATUS_CHOICES = (
        ('Scheduled', 'Scheduled'),
        ('Completed', 'Completed'),
        ('Skipped', 'Skipped')
    )
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='irrigation_schedules')
    date = models.DateField()
    amount_mm = models.FloatField()
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Scheduled')

    def __str__(self):
        return f"Irrigation for {self.farm.name} on {self.date}"

class ClimateScenario(models.Model):
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='climate_scenarios')
    scenario_name = models.CharField(max_length=255)
    temperature_change = models.FloatField(help_text="Celsius change")
    rainfall_change_percent = models.FloatField(help_text="Percentage change")
    impact_on_yield_percent = models.FloatField(blank=True, null=True)

    def __str__(self):
        return f"Scenario {self.scenario_name} for {self.farm.name}"

class MineralData(models.Model):
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='mineral_data')
    timestamp = models.DateTimeField(auto_now_add=True)
    calcium_ppm = models.FloatField()
    magnesium_ppm = models.FloatField()
    sulfur_ppm = models.FloatField()
    iron_ppm = models.FloatField()
    zinc_ppm = models.FloatField()
    copper_ppm = models.FloatField()
    manganese_ppm = models.FloatField()

    def __str__(self):
        return f"Minerals for {self.farm.name} on {self.timestamp.strftime('%Y-%m-%d')}"

class PlantData(models.Model):
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='plant_data')
    timestamp = models.DateTimeField(auto_now_add=True)
    leaf_area_index = models.FloatField()
    chlorophyll_content = models.FloatField()
    plant_height_cm = models.FloatField()
    disease_probability_pct = models.FloatField()
    yield_potential_kg_ha = models.FloatField()

    def __str__(self):
        return f"Plant Data for {self.farm.name} on {self.timestamp.strftime('%Y-%m-%d')}"
