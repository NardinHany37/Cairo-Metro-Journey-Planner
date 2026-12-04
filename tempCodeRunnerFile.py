from BST import BST
from Hashtable import Hashtable
from Merge_sort import Merge_sort
from metro_data import *
from station import Station
import station
stations = {}
lines = {
    "Line 1": [blue_line_1],
    "Line 2": [red_line_2],
    "Line 3": [green_line_3] + list(line_3_branches.values())
}

# for line_name, routes in lines.items():

#     for route in routes:

#         for station_name in route:
#             if station_name not in stations:
#                 stations[station_name] = Station(station_name)
            # stations[station_name].add_line(line_name)
for line,node in lines.items():
    for route in node:
        for i in route:
            if i not in stations:
                stations[i] = Station(i)
            stations[i].add_line(line)
            stations[i].is_interchange = True if len(stations[i].lines) > 1 else False
# print("Total Stations:", len(stations))
# print("\nSadat Information:")
# print("Name:", stations["Sadat"].name)
# print("Lines:", stations["Sadat"].lines)
# print("Interchange:", stations["Sadat"].is_interchange)
# print("\nHelwan Information:")
# print("Name:", stations["Helwan"].name)
# print("Lines:", stations["Helwan"].lines)
# print("Interchange:", stations["Helwan"].is_interchange)
stations_list = list(stations.keys())
hash_obj=Hashtable()
for i in stations_list:
    hash_obj.add(i)
hash_obj.display()
print(hash_obj.search("Maadi"))
bst=BST()
for i in stations_list:
    bst.insert(i)
print(bst.search("maadi").name)
merge_sort=Merge_sort()
sorted_stations = merge_sort.merge_algo(stations_list)
for name in sorted_stations:
    print(name)
