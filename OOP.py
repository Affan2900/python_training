class Player():
    def bark(self):
        print("woof")

p = Player()
# p.bark()

# if self not passed in bark() then it gives TypeError 
# because python consider it as Player.bark(p)

class Parent():
    def __init__(self,name, age): # even if we do not declare the self keyword, pyhton still passes it on auto 
        self.name = name
        self.age = age

class Child(Parent):
    def __init__(self,name,age):
        super().__init__(name,age)

c = Child("Affan",20)

# print(c.age) # 20

# if we using a class as inherited inside of another then, we can directly refer to its attributes
class Parent:
    speaks = ["English"]

class Child(Parent):
    def __init__(self):
        self.speaks = super().speaks + ["German"]

# When not to Use Class:
# simple script, just collecting data, performance-critical program

# ATTRIBUTES in PYTHON
# Class Attributes and Instance Attributes

class ObjCounter:
    num_instances = 0 # global scope
    def increase(self):
        # num_instances += 1 # error as it treats as local fn scope
        self.num_instances += 1 # per-object scope
        ObjCounter.num_instances += 1 # ObjCounter class-wide scope
        type(self).num_instances += 1 # class attribute on which class the obj actually is


c = ObjCounter()
c.increase()
# print(c.num_instances)
# print(ObjCounter.num_instances)

# Can't access instances through the Class, only from Instances but can access them in the child Class when Parent is passed through inheritance

# parent __init__() does not automatically run in the Child class even when it is passed for inheritance
class SampleClass:
    class_attr = 100

    def __init__(self, instance_attr):
        self.instance_attr = instance_attr

    def method(self):
        print(f"Class attribute: {self.class_attr}")
        print(f"Instance attribute: {self.instance_attr}")


# print(SampleClass.__dict__) # holds instances and attributes

# Dynamic Class and Instance attributes
# we can add instances to a class even after its declaration

john = {
    "name": "John",
    "age": 25
}
class Record:
    """ Holds a record of data"""

john_record = Record()

for item, value in john.items():
    setattr(john_record, item, value)

print(john_record.name)

# can also use dot notaiton
class User:
    pass
jane = User()
jane.name = "Jane Doe"

# same for methods
def __init__(self,name,job):
    self.name = name
    self.job = job

User.__init__ = __init__

# Property and Descriptor-Based Attributes
# function like behavior for attributes
# define inside a class
@radius.setter
def radius(self,value):
    if not isinstance(value, int | float) or value < 0:
        raise ValueError("Radius must be a non-negative number")
    self._radius = value

# when using same checks for more than one attributes, the code gets repetitive
# instead of writing the same code again use a descriptor
class PositiveNumber:
    def __set_name__(self, owner, name):
        self._name = name

    def __get__(self, instance, owner):
        return instance.__dict__[self._name]

    def __set__(self, instance, value):
        if not isinstance(value, int | float) or value <= 0:
            raise ValueError("positive number expected")
        instance.__dict__[self._name] = value

class Circle:
    radius = PositiveNumber()


class Square:
    side = PositiveNumber()

# Lightweight Slot attributes
__slots__ = ('x','y')
# removes the __dict__ and adds the descriptor objects on the class

# Instance methods
# simple functions inside class with self as first argument
#
# When calling the instance method suing the Class obj itself, we need to pass a self argument or instance reference otherwise they throw a typeError

# Class Method
# decorated with @classmethod
# first arg is cls (class reference)
# can be called on class or instance
@classmethod
def from_sequence(cls, sequence):
    return cls(*sequence)

# Static Method
# don't take cls or self argument
# use when logic is independent of class and instance
@staticmethod
def from_string(name):
    print(f"Hello {name}")


# Getter and Setter methods & Properties
    @name.setter
    def name(self, value):
        self._name = value.upper()
    # called on all the name variable declared in this class



# Debugging Python Classes
# AttributeError : 
    # when the attribute is not found in the instance, the class and then in the parent classes 
# TypeError:
    # when applying an operation or fn to an object that doesn't support it
# NotImplementedError:
    # when an abstract methods isn't implemented in a concrete class 


# Standard Library in Python

# Data Classes




# ALTERNATIVES to Inheritance
# Composition: has-a-relation
# better at encapsulation because it is not revealing entire interface
# With composition, only methods that we explicitly forward are reachable
class IndustrialRobot:
    def __init__(self):
        self.body = Body()
        self.arm = Arm()
    

# Aggregation: softer has-a relation
class Instructor:
    def __init__(self, name):
        self.name = name

class University:
    def __init__(self, name, instructors):
        self.name = name
        self.instructors = instructors   # passed in, not created here


# Association: 'uses-a' relationship

# Dependency Injection: passing dependencies as arguments 
IndustrialRobot(Body(), Arm())

# Make a class Abstract by adding an abstract method in it using Decorator
class Shape(ABC):
    @abstractmethod
    def area():
        pass