import csv
import os
from django.core.management.base import BaseCommand
from farm.models import Farm, SoilData, MineralData, PlantData, YieldPrediction
from django.contrib.auth import get_user_model
from datetime import datetime, timedelta

User = get_user_model()

class Command(BaseCommand):
    help = 'Import mock data from CSV files into the database'

    def handle(self, *args, **options):
        datasets_dir = r"c:\Users\vasan\Desktop\AGRO TWIN\datasets"
        
        # Get or create a default farm for a farmer
        farmer = User.objects.filter(role='FARMER').first()
        if not farmer:
            self.stdout.write(self.style.ERROR('No farmer user found. Please create a farmer user first.'))
            return

        farm, created = Farm.objects.get_or_create(
            farmer=farmer,
            name="Mock Demo Farm",
            defaults={
                'location_state': 'California',
                'location_district': 'Central Valley',
                'crop_type': 'Corn',
                'area_hectares': 100.0,
                'growth_stage': 'Vegetative',
                'seeding_date': datetime.now().date() - timedelta(days=45)
            }
        )

        # 1. Import Soil Data
        soil_file = os.path.join(datasets_dir, "soil_data.csv")
        if os.path.exists(soil_file):
            with open(soil_file, mode='r') as f:
                reader = csv.DictReader(f)
                SoilData.objects.filter(farm=farm).delete()
                soil_objs = []
                for row in list(reader)[:50]: # Limit to 50 for demo
                    soil_objs.append(SoilData(
                        farm=farm,
                        moisture_level=float(row['moisture_level']),
                        nitrogen=float(row['nitrogen']),
                        phosphorus=float(row['phosphorus']),
                        potassium=float(row['potassium']),
                        ph_level=float(row['ph_level'])
                        # timestamp will use auto_now_add or we can parse it
                    ))
                SoilData.objects.bulk_create(soil_objs)
            self.stdout.write(self.style.SUCCESS(f'Imported {len(soil_objs)} soil records.'))

        # 2. Import Minerals Data
        minerals_file = os.path.join(datasets_dir, "minerals_data.csv")
        if os.path.exists(minerals_file):
            with open(minerals_file, mode='r') as f:
                reader = csv.DictReader(f)
                MineralData.objects.filter(farm=farm).delete()
                min_objs = []
                for row in list(reader)[:50]:
                    min_objs.append(MineralData(
                        farm=farm,
                        calcium_ppm=float(row['calcium_ppm']),
                        magnesium_ppm=float(row['magnesium_ppm']),
                        sulfur_ppm=float(row['sulfur_ppm']),
                        iron_ppm=float(row['iron_ppm']),
                        zinc_ppm=float(row['zinc_ppm']),
                        copper_ppm=float(row['copper_ppm']),
                        manganese_ppm=float(row['manganese_ppm'])
                    ))
                MineralData.objects.bulk_create(min_objs)
            self.stdout.write(self.style.SUCCESS(f'Imported {len(min_objs)} mineral records.'))

        # 3. Import Plants Data
        plants_file = os.path.join(datasets_dir, "plants_data.csv")
        if os.path.exists(plants_file):
            with open(plants_file, mode='r') as f:
                reader = csv.DictReader(f)
                PlantData.objects.filter(farm=farm).delete()
                YieldPrediction.objects.filter(farm=farm).delete()
                plant_objs = []
                yield_objs = []
                for row in list(reader)[:50]:
                    plant_objs.append(PlantData(
                        farm=farm,
                        leaf_area_index=float(row['leaf_area_index']),
                        chlorophyll_content=float(row['chlorophyll_content']),
                        plant_height_cm=float(row['plant_height_cm']),
                        disease_probability_pct=float(row['disease_probability_pct']),
                        yield_potential_kg_ha=float(row['yield_potential_kg_ha'])
                    ))
                    # Also create a prediction record for demo visualization
                    yield_objs.append(YieldPrediction(
                        farm=farm,
                        predicted_yield_kg=float(row['yield_potential_kg_ha']),
                        confidence_score=90.0,
                        ai_insights=f"Predicted based on LAI of {row['leaf_area_index']}"
                    ))
                PlantData.objects.bulk_create(plant_objs)
                YieldPrediction.objects.bulk_create(yield_objs)
            self.stdout.write(self.style.SUCCESS(f'Imported {len(plant_objs)} plant and prediction records.'))
