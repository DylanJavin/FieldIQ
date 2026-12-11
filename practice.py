equipment = ["Motor", "Pump", "Generator", "Compressor"]

equipment.append("Fan")
equipment.remove("Pump")

print(equipment[0])
print(equipment[-1])
print(len(equipment))

property_vals = {
        "name": "generator",
        "temperature": 76,
        "operating_hours": 1500,
        "status": "active"
    }

print(property_vals["name"])
property_vals["temperature"] = 82

property_vals["manufacturer"] = "Caterpillar"

print(property_vals)

temperatures = [55, 82, 91, 67, 75, 88]

for temperature in temperatures:
    if temperature > 80:
        print(f"{temperature} High")
    else:
        print(f"{temperature} Normal")