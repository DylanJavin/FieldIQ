# FieldIQ
# Version 0.0.1
# Equipment Monitoring System

equipment = [
    {
        "name": "Motor",
        "temperature": 85,
        "operating_hours": 1200
    },
    {
        "name": "Pump",
        "temperature": 62,
        "operating_hours": 800
    },
    {
        "name": "Compressor",
        "temperature": 97,
        "operating_hours": 2500
    }
]

def check_equipment(records):
    for item in records:
        name = item["name"]
        temperature = item["temperature"]

        if temperature > 80:
            status = "Needs inspection"
        else:
            status = "Normal"

        print(f"{name}: {temperature}C - {status}")

print("Welcome to FieldIQ!")
print("-------------------")

check_equipment(equipment)