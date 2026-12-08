# class naming first letter must be capital in title
# class Students:
#     def __init__(self,name, age, student_id, course):
#         self.name = name
#         self.age = age
#         self.student_id= student_id
#         self.course = course

# stud = Students("John", 20, "12345", "Computer Science")
# print(stud.name)
# print(stud.age)
# print(stud.student_id)
# print(stud.course)
# print("__________________________")
# class Farm:
#     farm_name = "Green Farm"
#     def __init__(self,milk, chesse, maize):
#         self.milk = milk
#         self.chesse = chesse
#         self.maize = maize
# crops = Farm("10 liters", "5 kg", "20 kg")
# print(crops.farm_name)
# print(crops.milk)
# print(crops.chesse)
# print(crops.maize)

# class teachers:
#     university = "bayero University"
#     def __init__(self, name, age, subject):
#         self.name = name
#         self.age = age
#         self.subject = subject
# teachers = teachers("Mr. Smith", 35, "Mathematics")
# print("name: ", teachers.name)
# print("age: ", teachers.age)
# print("subject: ", teachers.subject)
# print("university: ", teachers.university)  # This will raise an AttributeError since 'university' is not defined in the class



#NEW CLASS EXAMPLE
# class Office:
#     company_name="kenechukwu company"
#     def __init__(self, name, age, position):
#         self.name=name
#         self.age=age
#         self.position=position
# worker= Office("kenechukwu", 25, "head clerk")
# print("company name:",Office.company_name)
# print("name:",worker.name)
# print("age:",worker.age)
# print("position:",worker.position)
# class School:
#     def __init__(self, name, age, student_id, course):
#      self.name = name
#      self.age = age
#      self.student_id = student_id
#      self.course =course
# school = School("kenneth",25, 34668,"computer science")
# print("name:",school.name)
# print("age:",school.age)
# print("student_id:",school.student_id)
# print("course:",school.course)

# class Car:
#     def __init__(self, name, color, brand, date_of_production):
# # attributes
#         self.name = name
#         self.color = color
#         self.brand = brand
#         self.date_of_production = date_of_production
# # object instantiation
# car1 = Car("Toyota", "Red", "Corolla", "2020")
# print("car name:",car1.name)
# print("car color:",car1.color)
# print("car brand:",car1.brand)
# print("car date of production:",car1.date_of_production)


class Student:
    name= "kenechukwu"
    age= 25

student = Student()
print("name:", student.name)
print("age:", student.age)