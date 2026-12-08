from abc import ABC, abstractmethod
class person:
    def __init__(self, name, age,gender,salary,school):
        self.name = name
        self.age = age
        self.gender = gender
        self.__salary = salary
        self._school = school

    def show_school(self):
        print("school:",self._school)
    def show_salary(self):
        print("salary:",self.__salary)




class school_member(person,ABC):
    @abstractmethod
    def display_details(self):
        pass





class teacher(  school_member):
    def __init__(self, name, age, gender, salary, school, role, description):
        super().__init__(name, age, gender, salary, school)
        self.name = name
        self.age = age
        self.gender = gender
        self.__salary = salary
        self._school = school
        self.role = role
        self.description = description

    def display_details(self):
            print("Name:", self.name)
            print("Age:", self.age)
            print("Gender:", self.gender)
            print("Salary:", self.__salary)
            print("School:", self._school)
            print("Role:", self.role)
            print("Description:", self.description)







class student(school_member):
    def __init__(self, name, age, gender, salary, school, role, description):
        super().__init__(name, age, gender, salary, school)
        self.name = name
        self.age = age
        self.gender = gender
        self.__salary = salary
        self._school = school
        self.role = role
        self.description = description

    def display_details(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Gender:", self.gender)
        print("Salary:", self.__salary)
        print("School:", self._school)
        print("Role:", self.role)
        print("Description:", self.description)


teacher1 = teacher("john", 45, "male", 5000000, "bayero university", "teacher","i am a teacher")
student1 = student("jane", 20, "female", 40000, "bayero university", "student","i am a student")
teacher1.display_details()
student1.display_details()
