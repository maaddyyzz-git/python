class Student:
    __student_details = {}
    @classmethod
    def getinfo(cls):
        student_name = input("Enter Student Name :\t")
        student_age = int(input("Enter Student Age :\t"))
        student_grade = input("Enter Student Grade :\t")

        cls.__student_details["Name"] = student_name
        cls.__student_details["Age"] = student_age
        cls.__student_details["Grade"] = student_grade
    @classmethod
    def display_info(cls):
        for student in cls.__student_details:
            print(cls.__student_details[student])
S = Student
S.getinfo()
S.display_info()