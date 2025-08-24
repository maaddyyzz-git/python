number_students = int(input("Enter the total number of students \t"))
student = []
total_marks = 0
for i in range(0, number_students):
    student.append(input("\nEnter the marks :\t"))
print(student)
print(type(student))
highest = student[0]
lowest = student[0]
for i in range(0, number_students):
    if student[i] > highest:
        highest = student[i]
for i in range(0, number_students):
    if student[i] < lowest:
        lowest = student[i]
for marks in student:
    total_marks = total_marks + int(marks)
average_marks = total_marks / number_students
print("Top scorer is \t"+ highest)
print("Runer UP is \t"+ lowest)
print("Average Score is \t"+ str(average_marks))
student.sort()
print("Printing the student list in ascending order" +str(student))
student.sort(reverse=True)
print("Printing the student list in descending order" +str(student))