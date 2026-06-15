# Question 1:

# class Employee:

#     def __init__(self):
#         self.__salary = 50000

#     def increment(self):
#         self.__salary += 10000

#     def deduct(self):
#         self.__salary -= 5000

#     def get_salary(self):
#         print("Salary", self.__salary)
        
# emp1 = Employee()
# emp2 = Employee()

# emp1.get_salary()
# emp1.increment()
# emp1.get_salary()
# emp1.deduct()
# emp1.get_salary()

# emp2.get_salary()
# emp2.increment()
# emp2.get_salary()
# emp2.deduct()
# emp2.get_salary()

"""Question 2"""

# from abc import ABC,abstractmethod

# class Vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass

#     @abstractmethod
#     def stop(self):
#         pass

#     @abstractmethod
#     def fuel_type(self):
#         pass

# class Car(Vehicle):
#     def start(self):
#         print("Car is Started")

#     def stop(self):
#         print("car stoped")

#     def fuel_type(self):
#         print("petrol")

# class Bike(Vehicle):
#     def start(self):
#         print("bike is Started")

#     def stop(self):
#         print("bike stoped")

#     def fuel_type(self):
#         print("petrol")

# class Tesla(Vehicle):
#     def start(self):
#         print("Tesla is Started")

#     def stop(self):
#         print("Tesla stoped")

#     def fuel_type(self):
#         print("petrol")


# car = Car()
# car.start()
# car.stop()
# car.fuel_type()

# bike = Bike()
# bike.start()
# bike.stop()
# bike.fuel_type()

# t = Tesla()
# t.start()
# t.stop()
# t.fuel_type()


"""Question 3"""

# class Father:
#     def property(self):
#         print("Father property")

#     def business(self):
#         print("father business")

# class Son(Father):
#     def study(self):
#         print("son is study book")

# class Daughter(Father):
#     def dance(self):
#         print("girl is dancing")

# class GrandChild(Son,Daughter):
#     def gaming(self):
#         print("boy likes play games")

# child = GrandChild()
# child.business()
# child.property()
# child.study()
# child.dance()
# child.gaming()


    
"""Question 4"""  # Exception Handling

class UnderAgeError(Exception):
    pass

class InvalidAgeError(Exception):
    pass


class AgeVerification:

    def set_age(self, age):
        try:
            if age < 0:
                raise ValueError

            elif age < 18:
                raise UnderAgeError

            elif age > 100:
                raise InvalidAgeError

            else:
                print("Valid age!")

        except ValueError:
            print("Negative age")

        except UnderAgeError:
            print("Under Age")

        except InvalidAgeError:
            print("Invalid Age")

        finally:
            print("Done")


a = AgeVerification()

a.set_age(20)



"""Answer 5"""


class AccountLockedError(Exception):
    pass


class Login:
    def __init__(self):
        self.__password = "python@123"
        self.__attempts = 3

    def login(self, password):
        try:
            if password == self.__password:
                print("Login successful")

            else:
                self.__attempts -= 1
                print("Remaining attempts =", self.__attempts)

                if self.__attempts == 0:
                    raise AccountLockedError

        except AccountLockedError:
            print("Account Locked")

        finally:
            print("Thank You")


l = Login()

l.login("123")
l.login("abc")
l.login("xyz")


"""Question 6"""



try:
    f = open("report.txt", "w")

    f.write("Rahul 85\n")
    f.write("Priya 90\n")
    f.write("Rohan 78\n")
    f.write("Sneha 92\n")
    f.write("Amit 65\n")

    f.close()

    f = open("report.txt", "r")

    for i in f:
        name, marks = i.split()

        if int(marks) > 80:
            print(name, marks)

    f.close()

except FileNotFoundError:
    print("File not found")

finally:
    print("Completed")




    """Question 7"""


import os

f = open("employees.txt", "w")
f.write("Rahul\n")
f.write("Priya\n")
f.write("Rohan\n")
f.close()

f = open("employees.txt", "r")
print(f.read())
f.close()

f = open("employees.txt", "a")
f.write("Sneha\n")
f.write("Amit\n")
f.close()

f = open("employees.txt", "r")
print(f.read())
f.close()

os.remove("employees.txt")

if os.path.exists("employees.txt"):
    print("File exists")
else:
    print("File deleted")




    """Question 8"""


name = ["Rahul", "Priya", "Rohan", "Sneha", "Amit"]

name.append("Ankit")

name.insert(2,"Neha")

name.remove("Rahul")

name.pop()

name.sort() 

print(name[::-1])

print(name[:3])


""""Answer 9"""

s1 = {"Python", "Java", "C", "Python", "Java", "PHP"}
print(s1)

s2 = {"Python", "Java", "HTML"}

print(s1.union(s2))
print(s1.intersection(s2))
print(s1.difference(s2))

city = ("Bhopal", "Indore", "Delhi", "Mumbai", "Bhopal")

print(city.count("Bhopal"))
print(city.index("Delhi"))

if "Delhi" in city:
    print("City Found")

try:
    city[0] = "Pune"

except TypeError:
    print("Tuple cannot be changed")



    """Answer 10"""


stu = {
    "Rahul": {"age": 20, "marks": 85},
    "Priya": {"age": 21, "marks": 90},
    "Rohan": {"age": 19, "marks": 78}
}

stu["Sneha"] = {"age": 22, "marks": 92}

stu["Rahul"]["marks"] = 95

del stu["Rohan"]

if "Priya" in stu:
    print("Present")

for k in stu.keys():
    print(k)

for v in stu.values():
    print(v)

for i in stu.items():
    print(i)

name_list = list(stu.keys())

print(name_list)



"""Answer 11"""


