correct_id = "admin"
correct_password = "drone123"

uid = input("User ID: ").lower()
pwd = input("Password: ").lower()

if uid == correct_id and pwd == correct_password:
    print("Drone connected successfully")
else:
    print("Invalid credentials")