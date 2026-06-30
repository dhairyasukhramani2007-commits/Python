altitudes = [0,15,42,78,120,118,115,50,20,0]

max_alt = max(altitudes)
index = altitudes.index(max_alt)

avg = round(sum(altitudes)/len(altitudes),2)

climb_rates = []

for i in range(len(altitudes)-1):
    climb_rates.append(altitudes[i+1]-altitudes[i])

steepest_climb = max(climb_rates)
steepest_descent = min(climb_rates)

trimmed = [x for x in altitudes if x != 0]

print(max_alt)
print(index)
print(avg)
print(climb_rates)
print(steepest_climb)
print(steepest_descent)
print(trimmed)