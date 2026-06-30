waypoints = (
 ("WP1",23.0225,72.5714,50),
 ("WP2",23.0312,72.5801,80),
 ("WP3",23.0401,72.5900,100),
 ("WP4",23.0225,72.5714,0)
)

print("Total =", len(waypoints))

for wp,name_lat,name_lon,alt in waypoints:
    print(wp,name_lat,name_lon,alt)

highest = waypoints[0]

for wp in waypoints:
    if wp[3] > highest[3]:
        highest = wp

print(highest)

print(("WP2",23.0312,72.5801,80) in waypoints)

try:
    waypoints[0][3] = 60
except TypeError:
    print("Waypoint data is immutable — mission integrity protected!")