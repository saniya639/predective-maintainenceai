import random
from datetime import datetime, timedelta


technicians = [
    "Alex",
    "John",
    "Maria",
    "Ravi",
    "Chen"
]


spare_parts = {
    "Overheating": "Cooling Fan",
    "High Vibration": "Bearing",
    "Pressure Spike": "Pressure Valve",
    "Normal": "None"
}


def schedule_maintenance(machine_id, failure_probability, root_cause):

    if failure_probability < 0.5:
        return {
            "maintenance_required": False,
            "message": "Machine healthy"
        }

    technician = random.choice(technicians)

    part = spare_parts.get(root_cause, "General Inspection")

    maintenance_time = datetime.now() + timedelta(hours=random.randint(2, 12))

    return {
        "maintenance_required": True,
        "machine_id": machine_id,
        "technician": technician,
        "spare_part": part,
        "scheduled_time": maintenance_time.strftime("%Y-%m-%d %H:%M"),
        "priority": "High" if failure_probability > 0.8 else "Medium"
    }
