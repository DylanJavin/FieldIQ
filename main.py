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
    },
    {
        "name": "Alternator",
        "temperature": 150,
        "operating_hours": 7000
    }
]

def status_checker(temp):
    if temp > 80:
        return True
    else:
        return False


def check_equipment(records):
    for item in records:
        name = item["name"]
        temperature = item["temperature"]

        if status_checker(temperature):
            status = "Needs inspection"
        else:
            status = "Normal"

        print(f"{name}: {temperature}°C - {status}")

def total_equipment(records):
    total = 0
    for item in records:
        total += 1

    print(f"Total equipment: {total}")


def number_of_inspections(records):
    inspection_count = 0
    for item in records:
        temp = item["temperature"]
        if status_checker(temp):
            inspection_count += 1

    print(f"Equipment needing inspection: {inspection_count}")



print("Welcome to FieldIQ!")
print("-------------------")

check_equipment(equipment)
total_equipment(equipment)
number_of_inspections(equipment)

