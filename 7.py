fleet = {
 "PX4_001":{"battery":87,"altitude":120,"status":"active","payload_kg":1.2},
 "PX4_002":{"battery":23,"altitude":0,"status":"grounded","payload_kg":0},
 "PX4_003":{"battery":56,"altitude":85,"status":"active","payload_kg":0.8},
 "PX4_004":{"battery":11,"altitude":30,"status":"returning","payload_kg":0.5},
}

fleet["PX4_005"] = {
    "battery":95,
    "altitude":0,
    "status":"standby",
    "payload_kg":0
}

removed = fleet.pop("PX4_002")
print(removed)

for drone,data in fleet.items():
    if data["status"] == "active":
        print(drone,data["battery"])

lowest = None

for drone,data in fleet.items():
    if data["altitude"] > 0:
        if lowest is None or data["battery"] < fleet[lowest]["battery"]:
            lowest = drone

print(lowest)

for drone,data in fleet.items():
    if data["battery"] < 30:
        data["status"] = "critical_low_battery"

for drone,data in fleet.items():
    print(drone,data)