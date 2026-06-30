x, y = map(int, input("Enter x y: ").split())

movement = input("horizontal/vertical: ").lower()
steps = int(input("Steps: "))

if movement == "horizontal":
    for i in range(steps):
        x += 1
        print((x,y))

elif movement == "vertical":
    for i in range(steps):
        y += 1
        print((x,y))