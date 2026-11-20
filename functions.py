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

# IMPORTANT: if we specify multiple comma-separated expression ina return statement, 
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

# CLosures in more depth
# an inner fn can access and update names in their enclosing fn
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

# Positional-Only Arguments
# argument beofre the "/" are positional only and can't be specified by keywords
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