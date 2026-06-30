waypoints = [(0,0),(3,4),(6,8),(10,8),(10,0)]

def total_distance(waypoints,index=0):
    if index == len(waypoints)-1:
        return 0

    x1,y1 = waypoints[index]
    x2,y2 = waypoints[index+1]

    dist = ((x2-x1)**2 + (y2-y1)**2)**0.5

    return dist + total_distance(waypoints,index+1)

def find_longest_leg(waypoints,index=0,max_dist=0):
    if index == len(waypoints)-1:
        return max_dist

    x1,y1 = waypoints[index]
    x2,y2 = waypoints[index+1]

    dist = ((x2-x1)**2 + (y2-y1)**2)**0.5

    if dist > max_dist:
        max_dist = dist

    return find_longest_leg(waypoints,index+1,max_dist)

print(total_distance(waypoints))
print(find_longest_leg(waypoints))