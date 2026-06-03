import csv
import random
import os
from datetime import datetime, timedelta

def create_datasets():
    datasets_dir = r"c:\Users\vasan\Desktop\AGRO TWIN\datasets"
    os.makedirs(datasets_dir, exist_ok=True)

    # 1. Soil Data
    soil_file = os.path.join(datasets_dir, "soil_data.csv")
    with open(soil_file, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["timestamp", "moisture_level", "nitrogen", "phosphorus", "potassium", "ph_level", "temperature"])
        
        start_date = datetime.now() - timedelta(days=365)
        for i in range(1000):
            current_date = start_date + timedelta(days=i)
            writer.writerow([
                current_date.strftime("%Y-%m-%d %H:%M:%S"),
                round(random.uniform(20.0, 80.0), 2),  # moisture level
                round(random.uniform(10.0, 100.0), 2),  # nitrogen
                round(random.uniform(5.0, 50.0), 2),   # phosphorus
                round(random.uniform(10.0, 80.0), 2),  # potassium
                round(random.uniform(5.5, 8.5), 2),    # pH level
                round(random.uniform(15.0, 40.0), 2),  # temperature
            ])

    # 2. Minerals Data
    minerals_file = os.path.join(datasets_dir, "minerals_data.csv")
    with open(minerals_file, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["sample_id", "calcium_ppm", "magnesium_ppm", "sulfur_ppm", "iron_ppm", "zinc_ppm", "copper_ppm", "manganese_ppm"])
        
        for i in range(1, 1001):
            writer.writerow([
                f"SND-{i:04d}",
                round(random.uniform(1000, 4000), 2),  # calcium
                round(random.uniform(100, 1000), 2),   # magnesium 
                round(random.uniform(10, 50), 2),      # sulfur
                round(random.uniform(10, 100), 2),     # iron
                round(random.uniform(1, 10), 2),       # zinc
                round(random.uniform(0.1, 5), 2),      # copper
                round(random.uniform(2, 20), 2),       # manganese
            ])

    # 3. Plants Data (useful for predicting yield_potential)
    plants_file = os.path.join(datasets_dir, "plants_data.csv")
    crop_types = ["Wheat", "Corn", "Rice", "Soybean"]
    growth_stages = ["Vegetative", "Flowering", "Yielding"]
    
    with open(plants_file, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([
            "plant_id", "crop_type", "growth_stage", "leaf_area_index", 
            "chlorophyll_content", "plant_height_cm", "disease_probability_pct", "yield_potential_kg_ha"
        ])
        
        for i in range(1, 1001):
            crop = random.choice(crop_types)
            stage = random.choice(growth_stages)
            base_yield = {"Wheat": 3000, "Corn": 8000, "Rice": 5000, "Soybean": 2500}[crop]
            
            lai = round(random.uniform(1.0, 6.0), 2)
            chlorophyll = round(random.uniform(20.0, 60.0), 2)
            height = round(random.uniform(50.0, 200.0), 2)
            disease = round(random.uniform(0.0, 100.0), 2)
            
            # Simple simulation for yield dependent on variables
            yield_multiplier = (lai / 3.5) * (chlorophyll / 40.0) * ((100 - disease) / 100)
            yield_val = round(base_yield * yield_multiplier + random.uniform(-200, 200), 2)
            
            if yield_val < 0:
                yield_val = 0.0
                
            writer.writerow([
                f"PLT-{i:04d}",
                crop,
                stage,
                lai,
                chlorophyll,
                height,
                disease,
                yield_val
            ])

if __name__ == "__main__":
    create_datasets()
    print("Datasets successfully generated in the 'datasets' folder.")
