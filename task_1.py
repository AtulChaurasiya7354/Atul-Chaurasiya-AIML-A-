# Task 1
# class Car:
#     def drive(self):
#         print("The car is driving.")

# class Bike:
#     def drive(self):
#         print("The bike is driving.")

# class Cycle:
#     def drive(self):
#         print("The cycle is driving.")

# c = Car()
# b = Bike()      
# cy = Cycle()    
# c.drive()
# b.drive()   
# cy.drive()



"""TASK 2"""

# class MobilePhone:
#     __battery = 100

#     def charge_battery(self):
#         self.__battery += 10
#         print(f"Battery charged. Current battery level: {self.__battery}%")

#     def use_phone(self):
#         self.__battery -= 10
#         print(f"Phone used. Current battery level: {self.__battery}%")

#     def check_battery(self):
#         print(f"Current battery level: {self.__battery}%")

# phone = MobilePhone()
# phone.check_battery()
# phone.use_phone()
# phone.charge_battery()


"""TASK 3"""

# from abc import ABC,abstractmethod

# class Vehicle(ABC):

#     @abstractmethod
#     def start(self):
#         pass
    
#     @abstractmethod
#     def stop(self):
#         pass

# class Car(Vehicle):

#     def start(self):
#         print("Car started")

#     def stop(self):
#         print("Car stopped")

# class Bike(Vehicle):

#     def start(self):
#         print("Bike started")

#     def stop(self):
#         print("Bike stopped")


# car = Car()
# bike = Bike()
# car.start()
# car.stop()  
# bike.start()    
# bike.stop()

