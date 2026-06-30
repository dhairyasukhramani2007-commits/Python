planned_zones = {"Z1","Z2","Z3","Z5","Z7"}
restricted_zones = {"Z3","Z5","Z6","Z8"}
cleared_zones = {"Z1","Z2","Z3","Z4","Z5","Z6","Z7","Z8"}

print(planned_zones & restricted_zones)
print(planned_zones - restricted_zones)
print(planned_zones ^ restricted_zones)

if planned_zones.issubset(cleared_zones):
    print("Planned zones are cleared")

planned_zones.add("Z9")
planned_zones.remove("Z7")

all_zones = planned_zones | restricted_zones | cleared_zones
print(len(all_zones))