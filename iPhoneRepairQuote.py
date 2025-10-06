import csv

def get_model_name(series, model):
    """Convert menu numbe                # Convert repair cost to float and handle 'n/a'
            try:
                if replacementType == 1:
                    repair_cost = float(values[4].replace('€', '').strip()) if values[4].strip() != 'n/a' else 0  # Screen Rep Cost
                else:
                    repair_cost = float(values[3].replace('€', '').strip()) if values[3].strip() != 'n/a' else 0  # Battery Rep Cost
                
                print(f"\n--- Quote for {model} ---")
                print(f"{'Screen' if replacementType == 1 else 'Battery'} Replacement")
                print(f"Total repair cost: €{repair_cost:.2f}")
                print("----------------------")el name from CSV."""
    models = {
        1: {1: 'iPhone 17 Pro Max', 2: 'iPhone 17 Pro', 3: 'iPhone 17 Plus', 4: 'iPhone 17'},
        2: {1: 'iPhone 16 Pro Max', 2: 'iPhone 16 Pro', 3: 'iPhone 16 Plus', 4: 'iPhone 16'},
        3: {1: 'iPhone 15 Pro Max', 2: 'iPhone 15 Pro', 3: 'iPhone 15 Plus', 4: 'iPhone 15'},
        4: {1: 'iPhone 14 Pro Max', 2: 'iPhone 14 Pro', 3: 'iPhone 14 Plus', 4: 'iPhone 14'},
        5: {1: 'iPhone 13 Pro Max', 2: 'iPhone 13 Pro', 3: 'iPhone 13 Mini', 4: 'iPhone 13'},
        6: {1: 'iPhone 12 Pro Max', 2: 'iPhone 12 Pro', 3: 'iPhone 12 Mini', 4: 'iPhone 12'},
        7: {1: 'iPhone 11 Pro Max', 2: 'iPhone 11 Pro', 3: 'iPhone 11'},
        8: {1: 'iPhone XS Max', 2: 'iPhone XS', 3: 'iPhone XR', 4: 'iPhone X'},
        9: {1: 'iPhone 8 Plus', 2: 'iPhone 8'},
        10: {1: 'iPhone 7 Plus', 2: 'iPhone 7'},
        11: {1: 'iPhone SE (2022)', 2: 'iPhone SE (2020)', 3: 'iPhone SE (2016)'},
    }
    return models.get(series, {}).get(model)

# First menu - choose iPhone series
numberIPhone = int(input("Please Select an iPhone base model: \n1. iPhone 17 Series \n2. iPhone 16 Series \n3. iPhone 15 Series \n4. iPhone 14 Series \n5. iPhone 13 Series \n6. iPhone 12 Series \n7. iPhone 11 Series \n8. iPhone X Series \n9. iPhone 8 Series \n10. iPhone 7 Series \n11. iPhone SE Series \n: "))

# Second menu - choose specific model
if numberIPhone == 1:
    iPhoneModel = int(input("Please Select an iPhone 17 Series model: \n1. iPhone 17 Pro Max \n2. iPhone 17 Pro \n3. iPhone 17 Plus \n4. iPhone 17 \n: "))
if numberIPhone == 2:
    iPhoneModel = int(input("Please Select an iPhone 16 Series model: \n1. iPhone 16 Pro Max \n2. iPhone 16 Pro \n3. iPhone 16 Plus \n4. iPhone 16 \n: "))
if numberIPhone == 3:
    iPhoneModel = int(input("Please Select an iPhone 15 Series model: \n1. iPhone 15 Pro Max \n2. iPhone 15 Pro \n3. iPhone 15 Plus \n4. iPhone 15 \n: "))
if numberIPhone == 4:
    iPhoneModel = int(input("Please Select an iPhone 14 Series model: \n1. iPhone 14 Pro Max \n2. iPhone 14 Pro \n3. iPhone 14 Plus \n4. iPhone 14 \n: "))
if numberIPhone == 5:
    iPhoneModel = int(input("Please Select an iPhone 13 Series model: \n1. iPhone 13 Pro Max \n2. iPhone 13 Pro \n3. iPhone 13 Mini \n4. iPhone 13 \n: "))
if numberIPhone == 6:
    iPhoneModel = int(input("Please Select an iPhone 12 Series model: \n1. iPhone 12 Pro Max \n2. iPhone 12 Pro \n3. iPhone 12 Mini \n4. iPhone 12 \n: "))
if numberIPhone == 7:
    iPhoneModel = int(input("Please Select an iPhone 11 Series model: \n1. iPhone 11 Pro Max \n2. iPhone 11 Pro \n3. iPhone 11 \n: "))
if numberIPhone == 8:
    iPhoneModel = int(input("Please Select an iPhone X Series model: \n1. iPhone XS Max \n2. iPhone XS \n3. iPhone XR \n4. iPhone X \n: "))
if numberIPhone == 9:
    iPhoneModel = int(input("Please Select an iPhone 8 Series model: \n1. iPhone 8 Plus \n2. iPhone 8 \n: "))
if numberIPhone == 10:
    iPhoneModel = int(input("Please Select an iPhone 7 Series model: \n1. iPhone 7 Plus \n2. iPhone 7 \n: "))
if numberIPhone == 11:
    iPhoneModel = int(input("Please Select an iPhone SE Series model: \n1. iPhone SE (2022) \n2. iPhone SE (2020) \n3. iPhone SE (2016) \n: "))

# Third menu - choose repair type
replacementType = int(input("Please Select a replacement type: \n1. Screen Replacement \n2. Battery Replacement \n: "))

# Get the full model name based on menu choices
model = get_model_name(numberIPhone, iPhoneModel)

# Read prices from CSV
found = False
with open('repairPricing.csv', newline='', encoding='utf-8') as f:
    content = f.readlines()
    for line in content[1:]:  # Skip header row
        values = line.strip().split(',')
        if not values[0]:  # Skip empty lines
            continue
        current_model = values[0].strip()
        if current_model == model:
            found = True
            # Get repair cost based on repair type
            try:
                if replacementType == 1:  # Screen
                    repair_cost = float(values[4].replace('€', '').strip()) if values[4].strip() != 'n/a' else 0  # Screen Rep Cost
                else:  # Battery
                    repair_cost = float(values[3].replace('€', '').strip()) if values[3].strip() != 'n/a' else 0  # Battery Rep Cost
                
                print(f"\n--- Quote for {model} ---")
                print(f"{'Screen' if replacementType == 1 else 'Battery'} Replacement")
                print(f"Total repair cost: €{repair_cost:.2f}")
                print("----------------------")
                input("Press Enter to exit...")
            except ValueError as e:
                print(f"Error: Invalid price data for {model}")
            break

if not found:
    print(f"Error: Could not find pricing data for {model}")
