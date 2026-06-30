drone_state = {
 "battery":18,
 "altitude":95,
 "signal_strength":40,
 "distance_from_home":850,
 "wind_speed":38,
 "obstacle_detected":True
}

trigger = False

if drone_state["battery"] < 20:
    print("CRITICAL: RTH triggered — Low Battery")
    trigger = True

if drone_state["signal_strength"] < 30:
    print("WARNING: RTH triggered — Signal Lost")
    trigger = True

if drone_state["wind_speed"] > 35:
    print("WARNING: RTH triggered — High Wind")
    trigger = True

if drone_state["obstacle_detected"]:
    print("CAUTION: Obstacle detected — Rerouting")
    trigger = True

if not trigger:
    print("All systems nominal")

alt = drone_state["altitude"]
bat = drone_state["battery"]

while alt > 0:
    alt = max(0, alt - 15)
    bat -= 1
    print("Altitude:", alt, "Battery:", bat)