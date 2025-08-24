input_list = [10,25,11.9,8,12,7,3]

even_list = [ item for item in input_list if item % 2  == 0]

odd_list = [ item for item in input_list if item % 2  != 0]
print(even_list)
print(odd_list)