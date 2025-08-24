registered_students = {"Adam joan","Eva williams","Jonathan","Zayeed","Daniel"}
attendees = {"Adam joan", "David", "Haezel wood","Jonathan"}

absentees = registered_students.difference(attendees)
extras = attendees.difference(registered_students)

print("Students who missed class :\t" ,absentees)
print("Students who attended but weren’t registered :\t" ,extras)