student_records = ((1001,"Zayeed Masood","A+"),(1001,"Cathrin","A"),(1001,"Kureshi","B"),(1001,"Stephan","B+"),(1005,"Adam","A+"))

"""Sorting using lamda"""

sorting_by_name = sorted(student_records,key=lambda x:x[1])

print(sorting_by_name)

sorting_by_grade = sorted(student_records, key=lambda x:x[2])

print(sorting_by_grade)

student_records_list = list(student_records)

print(type(student_records))

student_records_list.append((1006,"Joan","C"))

student_records = tuple(student_records_list)

print(student_records)
