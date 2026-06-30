move = int(input("Enter option (1-Roll, 2-Pitch, 3-Yaw): "))

if move == 1:
    print("Slow down left motors for left roll or right motors for right roll")
elif move == 2:
    print("Increase rear motors or front motors for pitch movement")
elif move == 3:
    print("Increase CW motors and decrease CCW motors for yaw")
else:
    print("Invalid option")