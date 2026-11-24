# super() allows a base class to use methods of parent / sibling
# class in a hierarchy

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * self.length + 2 * self.width

class Square(Rectangle):
    def __init__(self, length):
        super().__init__(length, length) 

# Method resolution example
class Cube(Square):
    # we can skip the __init__ def for super because it inherits from super
    def surface_area(self):
        face_area = super().area()
        return 6 * face_area

# Super allows to search for the required method in the MRO using 2 arg
# super(cls, obj) -> second arg provides mro and the first  one is the class to start the search after

# How is MRO resolved in Super in Multiple Inheritance
# 1.Left to Right
# 2.Child before parent
# 3.Order of the classes passed in the params

# [cls, obj] -> first argument determines the position while second argument determines the MRO list

# IMPORTANT: super() calls the next class with init in the MRO list even if that is parent or not

# DUNDER METHODS in Python
# 1. __new__() -> responsible for allocating memory for new obj
#   > Used when we want to control the process of creation of an obj, like assigning it an immutable value like float
#   which cannot be done in __init__() as it requires mutability

# 2. __init__() -> for initialization of an obj

# Representing obj as strings
# 3. __str__() -> diplsay human readable string represenation
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return f"{self.name} ({self.age} years old)"

# p = Person("Affan",23)
# print(p)

# 4. __repr__() -> developer-friendly representations: 

class Person:
    def __repr__(self):
        return f"{type(self).__name}(name='{self.name}', age={self.age})"
# returns: Person(name='John Doe', age=35)

# Supports multiple Arithmatic operators like
# .__mul__(self,other) -> the other should be of same type as self otherwise an error is thrown
# we can use these Artihmatic methods for Overloading like
    def __add__(self, other):
        if not isinstance(other, type(self)):
            raise TypeError(
                "unsupported operand for +: "
                f"'{type(self).__name__}' and '{type(other).__name__}'"
            )
        if not self.unit == other.unit:
            raise TypeError(
                f"incompatible units: '{self.unit}' and '{other.unit}'"
            )

        return type(self)(super().__add__(other), self.unit)


# More on the Artihmatic Operators
# a + b first calls __add__ on the left operand and on the right only if first fails 
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        print("__add__ called")
        if isinstance(other, Number):
            return Number(self.value + other.value)
        elif isinstance(other, int | float):
            return Number(self.value + other)
        else:
            raise TypeError("unsupported operand type for +")

# 10 + Number(5) fails on the above implementation so here we would have to use
# __radd__ -> Reflected Add
    def __radd__(self, other):
        return self.__add__(other)

# Method notation is also supported for the Comparison OPerator Methods
# __lt__(self, other)

# Identity Opeators
# when two variables point to same obj in the memory
# No Dunder method for it

# Membership Operators
# the in operator has the method __contains__(self, item)
class Stack():
    def __contains__(self,item):
        return item in self.items


# Bitwise Operators
# ~ -> __invert__()
# usage:
class BitWise:
    def __xor__(self,other):
        return self.__class__(self.value ^ other.value)
        

# Augmented assignment
# += -> __iadd__()
class Stack():
    def __idd__():
        self.items.extend(other.items)
        return self

# Introspecting Objects -> investigating about type, properties etc associated with an obj
# __dir__() -> returns all in list, __hasattr__(), __isinstancecheck__(), __subclasscheck__()


# Retreiving Attributes
# __getattribute__ called on every attribute access 
# __getattr__ called when attribute not found in the class

# Setting Attribute
# __setattr__()

# Deleting Attributes
# __delattr__()
# we can alter this method to restrict deletion of attributes in our objects
def __delattr__(self, name):
    raise AttributeError(
        f"'{type(self).__name__}' does not support attribute deletion"
    )


# Managing Attributes through Descriptors
# Descriptor classes are used to avoid repetitive code for applying same validation, formatting or logging logic
class NonNegative:
    def __set_name__(self, owner, name): # IMPORTANT: this is used for isolation of each instance attribute so they don't mixup and modify each other
        self.name = name
    
    def __get__(self, instance, owner=None):
        pass

# Iterators and Iterables

# an iterator is an obj that implements iterator protocol
# requires two methods:
# __iter__() -> return self, the curr obj
# __next__() -> return next value in data stream

class FibonacciIterator:
    self.index = 0
    self.curr = 0
    self.next = 1
    self.stop = 10

    def __iter__():
        return self
    
    def __next__():
        if self.index < self.stop:
            self.index += 1
            fib_num = self.curr
            self.curr, self.next = (
                self.next,
                self.curr + self.next
            )
            return fib_num
        else:
            raise StopIteration

# Iterable -> Any object we can loop over like list, strings, dicts in python
# just defining iter() inside any obj can make it iterable


# Making objects Callable
# same as callable instances

# Custom Sequence and Mapping
# list, tiples and strings -> Sequence types
# Dict -> Mapping types

# we can create custom one's by implementing a few methods:
# Sequence: __getitem__ , __len__ and __reversed__


# Handling Setup and Teardown w/ Context Managers
# Context Managers are obj that automatically open
# and close a file when work on it is done 

# using __enter__() -> setup runtime, acquire resource and may return an obj
# and __exit__() -> cleans runtime context, release resources and handles exceptions


