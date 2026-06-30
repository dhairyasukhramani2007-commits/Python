max_takeoff_weight = 4.5
frame_weight = 1.2
battery_weight = 0.8
num_propellers = 4
motor_weight = 0.075
is_gps_enabled = True
gps_module_weight = 0.05

payload = max_takeoff_weight - (frame_weight + battery_weight +
    (num_propellers * motor_weight) + gps_module_weight)


print("Maximum Payload =", payload)

print(type(max_takeoff_weight))
print(type(frame_weight))
print(type(battery_weight))
print(type(num_propellers))
print(type(motor_weight))
print(type(is_gps_enabled))
print(type(gps_module_weight))

print(payload >= 1.8)

max_takeoff_weight_grams = int(max_takeoff_weight * 1000)
print(max_takeoff_weight_grams)