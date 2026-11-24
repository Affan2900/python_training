# Functions allow modularity, abstraction, encapsualtion, reusability, maintainability, testability


# Positional Arguments
# Default Arguments


# Keyword Arguments to avoid ambiguity of position
calculate_cost(item="Apple", cost=2, quantity=10)

# IMPORTANT: when using combination of both positional and keyword
# the positonal one must come first, can't add a 
# positional argument after a keyword one has been added

# What can a function do?
# -> produce a side effect
# -> return a value
# -> or both of above

# IMPORTANT: if we specify multiple comma-separated expression in a return statement, 
# then they are returned as a TUPLE obj
# However the function can return any obj

# predicate fn like all() -> are all elements truthy,
# any() -> at least one element truthy, 

# hasatttr() -> does obj has an attribute passed in the arg
print(hasattr(buddy,"species"))

# isinstance()
print(isinstance(42,int))

# issubclass()
print(issubclass(Dog,Buddy))



# Returning Generator Iterators
# iterate over a stream of data w/out storing entire dataset in memory at once
# use yield kw to convert a normal fn to a generator fn
def cumulative_avg(numbers):
    total = 0
    for items, number in enumerate(numbers, 1):
        total += number
        yield total / items

for cum_average in cumulative_average(values):
    print(f"Cumulative average: {cum_average:.2f}")

# Cumulative average: 5.00
# Cumulative average: 4.00
# Cumulative average: 5.33
# Cumulative average: 4.50
# Cumulative average: 4.60

# Creating Closures
# in python internals, a CELL is a wrapper obj that stores variables shared between outer and inner fn

# IMPORTANT: normally a fn stores variables in a call stack which gets destroyed when reutrn
# but if an inner fn references a var from its enclosing outer, python moves that to CELL OBJ 
# in heap so the inner one can access and mutate it

# Closures in more depth
# an inner fn can access and update names in their enclosing fn but update requires it to be referenced using nonlocal
# the oppsoite is not true

# IMPORTANT: to turn an inner fn into a closure, it must be returned by
# the outer fn and contain variables from the outer fn scope

# EXAMPLE 1:
def outer_fn():
    name = "Affan"
    def inner_fn():
        print(f"Hi, {name}")
    inner_fn()

# EXAMPLE 2:
def outer_fn():
    name = "Affan"
    def inner_fn():
        print(f"Hi, {name}")
    return inner_fn()

# In e.g 1, the outer fn do not get a reference to inner fn so 
# its names won't be available outside the outer fn

# in e.g. 2, the outer fn returns a ref to the inner fn
# so when we call outer_fn, we get a fn obj instead of greeting

# Also __iadd__ adds in-place, so reference is updated too. While a = a+ [2], make a new copy

# IMP: int python, integers are immutable that is why we require nonlocal kw here
def make_counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment 



# CREATING CLOSURES TO RETAIN STATE

# Creating Factory Fn
def make_root_calculator(root_degree, precision=2):
    def root_calculator(number):
        return round(pow(number, 1/root_degree), precision)
    return root_calculator

square_root = make_root_calculator(2,4)
cube_root = make_root_calculator(3,4)

square_root(42)
cube_root(1000)


# Building Stateful Functions
# use closure to retain state between fn calls
def cumulative_average():
    data = []
    def avg(value):
        data.append(value)
        return sum(data) / len(data)
    return avg


# Callback Functions
def callback(text):
    def closure():
        label.config(text=text)
    return closure


button = tK.Button(
    command = callback("Hi")
)

# Writing Decorators
# decorator is just a wrapper that takes in a function as argument and it can do something 
# before and after invocation of that function
# Types:
# function based -> function in and function out (which are basically closures)
# @decorator is short for func = decorator(func)
# Class based 

# Implementing Memoization w/ Closure
# Memoization is a common caching technique to prevent a function 
# from running again with same inputs
# works by storing result for a given input args
def memoize(function):
    cache = {}
    def closure(number):
        if number not in cache:
            cache[number] = function(number)
        return cache[number]
    return closure

@memoize
def slow_operation(number):
    sleep(0.5)


# Encapsualtion with Closures
# Encapsulation -> protecting object's data from outside world and preventing direct access
# python has no concept of public, protected or private instead
# it uses naming conventions to suggest visibility: name, _name and __name

# Instead we can use Closure to to achieve stricter data encapsulation
def Stack():
    _items = []

    def push(item):
        _items.append(item)
    
    def pop():
        return _items.pop()
    
    def closure():
        pass

    closure.push = push # as fn are objects, so we can attach arbitrary attributes to them
    closure.pop = pop
    return closure

my_stack = Stack()
my_stack.push(10)
my_stack.push(20)
print(my_stack.pop())


# an Alternative to Closures is Callable Instance method in Class
class RootCalulator:
    def __init__(self,root_degree,precision=2):
        self.root_degree = root_degree
        self.precision = precision

    def __call__(self,number):
        return round(pow(number, 1/self.root_degree), self.precision)

square_root = RootCalulator(2,4)
cube_root = RootCalulator(3,4)

print(square_root(42))
print(cube_root(1000))
# By providing the .__call__() method, you transform your class instances into callable objects

# Do not pass Mutable obj as fn params, because the obj is saved on the fn itself 
# even when fn is called by 2 different instances of a class
# e.g:
def append(item, target= []):
    target.append(item)
    return target

append_to(1)
#[1]
append_to(2)
#[1, 2]
append_to(3)
#[1, 2, 3]

# What is Keyword Argument -> connect(host="localhost")
# *args and **kwargs -> python packs the args into a tuple and kwargs into dict

# Packing and Unpacking Arguments

# Packing -> bundling multiple values into a single container


# Unpacking -> extract those values back into individual variables
def f(*args):
    print(args)

t = (1, 2, 3)
f(*t)      # (1, 2, 3)  
# EXAMPLE EXPLANATION: because *t was passed as an argument so it is first unpacking 
# t = (1,2,3) into 1,2 and 3 individual variables, and then because the fn def contain *args, so it then repacks into a tuple (1,2,3)


# IMPORTANT: packing is done in function definition while unpacking during function calling
# *unpacking positional args, ** unpacking keyword args

# Positional-Only Arguments
# argument before the "/" are positional only and can't be specified by keywords
def format_name(first_name, last_name, / , title = None):
    pass

# Keyword-Only Arguments
# two ways to do this:
# a bare * in the params
def connect(host, *, port=5432, timeout=10):
    pass
# after *args (remember args can be any word )
def log(*messages, sep=" ", end="\n"):
    pass

# An example contianing combination of above both:
# function (x,y,/,z,w,*,a,b)

# Packing and Unpacking arguments
# preceding an iterable with * is an unpacking operation 
numbers = [12,22,44]
# during invocation only => unpacked values are assgined to the variables defined in fn argument
def function(x,y,z):
    pass
function(*numbers)


# In the following example: the unpacking an the *args is used simultaneously
def function(*args):
   print(args)


numbers = [1, 2, 3, 4, 5]
function(*numbers)
#(1, 2, 3, 4, 5)

# Unpacking Keyword Arguments:
def function(one,two,three):
    pass
numbers = {"one":1,"two":2,"three":3}
function(**numbers)
# {"one":1,"two":2,"three":3}

# Docstrings and Annotations
# Docstrings: explain what a fn does -> include return types, args, errors it raises and examples
# use print(fn.__doc__) to print a fn docstring
print(average.__doc__)

# Annotations
# give hints to the caller about types
def foo(a:int, b:str) -> float:
    pass

def una(a:int = 10, **kwargs) -> Optional[str]:
    pass
# can view annotations using 
print(una.__annotations__)

# Static type checks
def add(a: int | float, b: int | float) -> int | float:
    return a + b


# Asynchronus Functions
# asynchornus fn depend on coroutine functions which return a coroutine obj
# which can be entered, exited and resumed at different points

# Call Stack, MicroTask Queue, MacroTask Queue
# Once the Call Stack is completely empty, the Event Loop moves the
# continuation from the Microtask Queue back onto the Call Stack

# Partial Functions in Python
# from a already defined function, fix some arguments of it, either psoitionally or using keyword naming
# Can use *args and **kwargs in them as well
# A normal function
def add(a, b, c):
    return 100 * a + 10 * b + c

# A partial function with b = 1 and c = 2
add_part = partial(add, c = 2, b = 1)

# Calling partial function
print(add_part(3))


# LAMBDA Functions
# special funciton without the Function name
# Syntax: lambda [parameters]: expression
greet_user = lambda name: print(f'Hey {name}')
greet_user("Affan")


# Monkey Patching:
# overriding modules at runtime
# monk.py
class A:
    def func():
        print("func is being called")


def monkey_f():
    print("func is being monkey patched")

monk.A.func = monkey_f
obj = monk.A()
obj.func()


# Thinking Recursively
houses = ["H1", "H2", "H3", "H4", "H5", "H6"]

def delvier_recursively(houses):
    if len(houses) == 1:
        print(f"Delivering to the last house {houses[0]}")
    else:
        mid = len(houses) // 2
        first_half = houses[:mid]
        second_half = houses[mid:] 
        
        delvier_recursively(first_half)
        delvier_recursively(second_half)

# factorial with recursive
def factorial_recursive(n):
    if n==1:
        return 1
    else:
        return n * factorial_recursive(n-1)


# Managing States:
# -> Thread the state by passing it in argument through each recursive calls
# -> Keep the state in global

# IMPORTANT: nonlocal -> variable in  outer scope but not global scope
# gloabl -> in the global scope

# Recursive Data Structure in Python: A data structure is recursive if it can be
# deﬁned in terms of a smaller version of itself.
# Starting w/ empty list we can generate any list recurisvely

attach_head(1,                                                  # Will return [1, 46, -31, "hello"]
            attach_head(46,                                     # Will return [46, -31, "hello"]
                        attach_head(-31,                        # Will return [-31, "hello"]
                                    attach_head("hello", [])))) # Will return ["hello"]


# Can use memoization, LRU cache in recursion to avoid computing the same thing multiple times

# WHAT IS TAIL-CALL ELIMINATION:
# if a functions final call is to call itself, then the
# compiler uses the current stack instead of allocating a new one

# WHY PYTHON DID NOT ADD THEM: because they erased the stack this making
# debugging hard

# NO STRUCTURAL SHARING in python: in other languages linked list are immutable thus dividng them use O(1) time and space
# but in python dividing using [:1] makes a new copy