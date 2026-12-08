# # week 6 practice
# #class naming first letter must be capital in title
# class House:
#     state= "enugu state"
#     def __init__(self, tenant_name, tenant_age, tenant_id, tenant_address):
#         self.tenant_name = tenant_name
#         self.tenant_age = tenant_age
#         self.tenant_id = tenant_id
#         self.tenant_address = tenant_address
# person = House(" ken", "23", "345q6","oloto 1 odenigbo road")
# person1 = House("kenechukwu", "25", "345q6","oloto 1 odenigbo road")
# print("tenant name:",person.tenant_name)
# print("tenant age :",person.tenant_age)
# print("tenant_id:", person.tenant_id)
# print("tenant address:", person.tenant_address)
# print("state:" , House.state)
# print("__________________________")

# # print("tenant name:", person1.tenant_name)
# # print("tenant age :", person1.tenant_age)
# # print("tenant_id:", person1.tenant_id)
# # print("tenant address:", person1.tenant_address)

# class School:
#     school_name = "bayero university"

#     @classmethod
#     def get_school_name(cls, new_school_name):
#         cls.school_name = new_school_name
#         return cls.school_name
# student.change_school_name = School.get_school_name("university of lagos")
# print("school name:", student.change_school_name)
class bankaccount:
    amount= 1000
    def __init__(self, account_balance):
        self.account_balance = account_balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")

account = bankaccount(1000)
account.deposit(500)  # Deposited 500. New balance: 1500
account.show_balance()