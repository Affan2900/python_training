# Q1
(a)
D.init
B.init
C.init
A.init

(b)
[D,B,C,A,object]
# why not B,A,C


(c)
D.init
B.init
A.init
# Still don't understand how __mro__ is made
# By passed C because B.__init__ will point to A


# Q2
(a)
class Named():
    def __init__(self,*,name, **kwargs):
        super().__init__(**kwargs)
        self.name = name

class Aged():
    def __init__(self,*,age,**kwargs):
        super().__init__(**kwargs)
        self.age = age

# NOT CORRECT as the rest of arguments not being passed down

(b)
# Raised by Employee class and exception should be excepting 3 params but got 4
# It should be that object.__init__() at end of MRO takes exactly one argument

(c) 
# dont know


#Q3
c.greet() # Child>Left>Base Right>Base Base

super(Child,c).greet() # Left>Base Right>Base Base

super(Left,c).greet() # Right>Base Base

super(Right,c).greet() # Base

(b) 
# We would get error beacause Left is not in __mro__ of the Base()



# Q4
(a)
class Square(Rectangle):
    def __init__(self,side):
        super().__init__(side,side)
    
    def __setattr__(self,name,value):
        if name in ("lenght","width"):
            super().__setattr__("lengt",value)
            super().__setattr__("width",value)
        else:
            super().__setattr__(name,value)        
# Can also be done using the @length.setter and @width.setter

(b)
# Because Square has called the super.__init__() method thus the side 
# argument is passed on to Rectangle.__init__()

# But the question was different and in the question the self refers to Square instance
# so python finds its __setattr__

(c)
def stretch(r):
    if isinstance(r,Rectangle):
        r.length *= 2
        r.width *=2
    else:
        raise NotImplementedError("Not implemented for this type")


# Q5
(a)
class PositiveFloat(float):
    def __new__(cls,value):
        v = round(float(value),2)
        if v <= 0:
            raise ValueError("value must be positive")
        return super().__new__(cls,v)   

(b)
# Because init requires an object initializationa and then it mutates that object
# but float is an immutable

(c)
class Registry():
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not hasattr(self,"items"):
            self.items = []


# Q6
(a)
class Point():
    def __init__(self,x,y):
        self.x = x
        self.y = y
    
    def __str__(self):
        print(f"({self.x}, {self.y})")
    
    def __repr__(self):
        print(f"Point(x={self.x}, y={self.y})")
    

(b)
"(1,2)"
[1,2]

# Q8
# A.__radd__, A.__add__, B.__add__
# A.__radd__, A.__add__, C.__add__
# C.__radd__, A.__add__
# C.__radd__, 
# A.__radd__, A.__add__, C.__add__

# left is __add__ while right is __radd__

# IMPORTANT EDGE CASE: if type(right) is subclass of type(left) and overrides __radd__ then 
# it uses the __radd__ of the right



# Q12
class AccessCounter():
    def __init__(self):
        self.counts = {}
    
    def __getattribute__(self,name):
        # we have to do this because otherwise it will go in infinite recursion
        if name not in self.__dict__:
            return f"<missing {name.upper()}>"
        self.counts[name] = self.counts.get(name,0) + 1
        return super().__getattribute__(name) 



