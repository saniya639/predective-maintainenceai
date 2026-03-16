from collections import Counter


def predict_spare_parts(sensor_database):

    parts_needed = []

    for machine in sensor_database:

        if machine.get("root_cause") == "High Vibration":
            parts_needed.append("Bearing")

        elif machine.get("root_cause") == "Overheating":
            parts_needed.append("Cooling Fan")

        elif machine.get("root_cause") == "Pressure Spike":
            parts_needed.append("Pressure Valve")

    if len(parts_needed) == 0:
        return {"message": "No spare parts needed"}

    part_count = Counter(parts_needed)

    return dict(part_count)
