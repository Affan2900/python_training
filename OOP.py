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
print(c.num_instances)
print(ObjCounter.num_instances)

# Can't access instances through the Class, only from Instances but can access them in the child Class when Parent is passed through inheritance

# parent __init__() does not automatically run in the Child class even when it is passed for inheritance
class SampleClass:
    class_attr = 100

    def __init__(self, instance_attr):
        self.instance_attr = instance_attr

    def method(self):
        print(f"Class attribute: {self.class_attr}")
        print(f"Instance attribute: {self.instance_attr}")


print(SampleClass.__dict__) # holds instances and attributes

# Dynamic Class and Instance attributes