# KEYS must be unique in python dict

john = {"name": "John Doe", "age": 25, "job": "Python Developer"}

jane = dict(name="Jane Doe", age=24, job="Web Developer") 

print(john.items())
print(john.keys())
print(john.values())

# Sets
# unordered and mutable
# Use curly braces too but only have single values

# IMPORTANT: empty {} -> create dict instead of set because they came first
#

# for set() need to provide an iterable for adding objects
print(set([1,2,3,4,5,6]))


# Can apply Union, Intersection and Difference to sets
# Union can also be applied to dict as a whole and for keys and items but & and - are available for keys and items only

print("---------------------------------------------------------------------------------")
print(john.items()) # prints tuple of key-value pairs
print(john.keys()) # prints set of keys only
