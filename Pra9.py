#Define a Circle class to create a circle with radius r using the constructor.
#Define an Area() method of the class which calculates the area of the circle.
#Define a Perimeter() method of the class which allows you to calculate the perimeter of the circle.

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        area = (22/7)* self.radius**2
        return area

    def perimeter(self):
        perimeter = 2 *(22/7) * self.radius
        return perimeter

c1 = Circle(6)
print(c1.area())
print(c1.perimeter())


#Define a Employee class with attributes role, department & salary. This class also has a showDetalis() method.
#Create an Engineer class that inherits properties from Employee & has additional attributes: name & age.

class Employee:
    def __init__(self, role, department, salary):
        self.role = role
        self.department = department
        self.salary = salary

    def showDetalis(self):
        print("role =", self.role)
        print("department =", self.department)
        print("salary =", self.salary)

class Engineer(Employee):
    def __init__(self, name, age):
        self.name = name
        self.age = age
        super().__init__("Deveploer", "IT", "75,000")

engg1 = Engineer("Elon Mask", 40)
engg2 = engg1.showDetalis()


#Create a class called Order which stores item & its price.
#Use Dunder function __gt__() to convey that:
    #order1 > order2 if price of order1 > price of order2

class Order:
    def __init__(self, item, price):
        self.item = item
        self.price =  price

    def __gt__(self, ord2):
        return self.price > ord2.price

ord1 = Order("Chips", 20)
ord2=  Order("Tea", 15)

print(ord1 > ord2)

















