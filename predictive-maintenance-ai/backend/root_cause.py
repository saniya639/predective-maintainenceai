def find_root_cause(temperature, vibration, pressure):

    if temperature > 100:
        return {
            "cause": "Overheating",
            "issue": "Cooling system failure",
            "solution": "Check cooling fan and lubrication"
        }

    elif vibration > 0.9:
        return {
            "cause": "High Vibration",
            "issue": "Possible bearing damage",
            "solution": "Inspect bearing and alignment"
        }

    elif pressure > 45:
        return {
            "cause": "Pressure Spike",
            "issue": "Hydraulic blockage",
            "solution": "Check pressure valves"
        }

    else:
        return {
            "cause": "Normal",
            "issue": "No major issue detected",
            "solution": "Continue monitoring"
        }
