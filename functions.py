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

# predicate functions like all() -> are all elements truthy,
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
# in python internals, a CELL is a wrapper obj that stores variables shared between outer and inner functions

# IMPORTANT: normally a fn stores variables in a call stack which gets destroyed when reutrn
# but if an inner fn references a var from its enclosing outer, python moves that to CELL OBJ 
# in heap so the inner one can access and mutate it