temperature_data = ((32,36),(28,34),(29,32),(35,45),(39,46))

length = len(temperature_data)

total_min_temp = sum(item[0] for item in temperature_data)

total_max_temp = sum(item[1] for item in temperature_data)

average_min_temp = total_min_temp / length

average_max_temp = total_max_temp / length

print("Average of all minimum Temperature :\t"+ str(average_min_temp))

print("Average of all maximum Temperature :\t"+ str(average_max_temp))