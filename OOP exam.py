##Task 1 - Creating a Class (8 Marks)
##Create a Vehicle class with name, capacity and a display_info() method.

class Vehicle:
    def __init__(self, name, capacity):
        self.name= name
        self.capacity = capacity
    def display_info(self):
        print(f"vehicle name: {self.name},Capacity: {self.capacity}")
v1 = Vehicle("Mclaren F1", 2)
v1.display_info()

##Task 2 - Inheritance (10 Marks)
##Create a Bus class that inherits from Vehicle, stores a route number and overrides display_info().

class Bus(Vehicle):
    def __init__(self, name, capacity, route_number):
        super().__init__(name, capacity,)
        self.route_number = route_number
    def display_info(self):
        print(f"Bus Name: {self.name}, Capacity: {self.capacity}, Route {self.route_number}")
b1 = Bus("Big aah bus", 200, 67)
b1.display_info()

##Task 3 - Encapsulation (10 Marks)
##Create a Driver class with a private salary attribute, plus getter and setter methods. Prevent salaries
####below £20,000.

class Driver:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = 0
        self.set_salary(salary)
    def get_salary(self):
        return self.__salary
    def set_salary(self, new_salary):
        if new_salary >= 20000:
          self.__salary = new_salary
        else:
            print("Error, salary cannot be under £20,000")
d1 = Driver("Alex", 25001)
print(f"Starting Salary: £{d1.get_salary()}")
d1.set_salary(18000)
d1.set_salary(28000)
print(f"updated salary: £{d1.get_salary()}")
##Task 4 - Polymorphism (8 Marks)
##Create Car, Boat and Plane classes with a move() method. Store objects in a list and call move()
##using a loop.
class Car:
    def move(self):
        print("Driving")
class Boat:
    def move(self):
        print("Sailing")
class Plane:
    def move(self):
        ("Flying")
transport_list = [Car(), Boat(), Plane()]

for item in transport_list:
    item.move()
##Task 5 - Challenge Extension (4 Marks)
##Create an ElectricBus class inheriting from Bus and displaying battery level.

class ElectricBus(Bus):
   
    def __init__(self, name, capacity, route_number, battery_level):
        super().__init__(name, capacity, route_number)
        self.battery_level = battery_level
       
    def display_info(self):
        print(f"Electric Bus: {self.name}, Capacity: {self.capacity}, Route {self.route_number}, Battery level:{self.battery_level}%")

eb1 = ElectricBus("Big aah electric bus", 500, 6700, 1)
eb1.display_info()