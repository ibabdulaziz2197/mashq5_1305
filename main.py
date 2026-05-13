3
class Phone:
    def __init__(self, model, battery):
        self.model = model
        self.__battery = battery


    def get_battery(self):
        return self.__battery


    def set_battery(self, new_battery):
        self.__battery = new_battery



p1 = Phone('iPhone 15', 90)


print(p1.model)
print(p1.get_battery())


p1.set_battery(100)


print(p1.get_battery())


# 4
class Teacher:
    def __init__(self, fullname, salary):
        self.fullname = fullname
        self.__salary = salary


    def get_salary(self):
        return self.__salary


    def set_salary(self, new_salary):
        self.__salary = new_salary



t1 = Teacher('Karimov Aziz', 500)


print(t1.fullname)
print(t1.get_salary())


t1.set_salary(700)


print(t1.get_salary())


# 5
class Laptop:
    def __init__(self, brand, ram):
        self.brand = brand
        self.__ram = ram

    def get_ram(self):
        return self.__ram

    def set_ram(self, new_ram):
        self.__ram = new_ram



l1 = Laptop('HP', 8)


print(l1.brand)
print(l1.get_ram())


l1.set_ram(16)
print(l1.get_ram())
