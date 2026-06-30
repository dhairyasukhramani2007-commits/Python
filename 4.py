telemetry = "DRONE_ID:PX4_001|ALT:120.5m|SPEED:18.3kmph|BATT:67%|STATUS:HOVERING|GPS:23.0225N,72.5714E"

# Extract using slicing
drone_id = telemetry[9:16]

altitude = float(telemetry[21:26])

speed = float(telemetry[34:38])

battery = int(telemetry[48:50])

status = telemetry[59:67]

gps = telemetry[72:]

print("Drone ID:", drone_id)
print("Altitude:", altitude)
print("Speed:", speed)
print("Battery:", battery)
print("GPS:", gps)

# Check HOVER (case-insensitive)
print("Contains HOVER:", "HOVER" in status.upper())

# Replace HOVERING with RETURNING_HOME
new_telemetry = telemetry.replace("HOVERING", "RETURNING_HOME")
print(new_telemetry)

# GPS coordinates
latitude = gps[:8]
longitude = gps[9:]

print(f"[{drone_id}] Alt: {altitude}m | Batt: {battery}% | Coords: {latitude}, {longitude}")