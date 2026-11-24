# KEYS must be unique in python dict and HASHABLE so cannot use a set as a 
# key d[[1, 2]] = "e" -> (Gives Type Error)

# Edge Cases: 
# -> An immutable tuple that holds a mutable list is still unhashable
# -> a mutable custom obj like class Foo: pass is hashable d[Foo()] = '3'

john = {"name": "John Doe", "age": 25, "job": "Python Developer"}

jane = dict(name="Jane Doe", age=24, job="Web Developer") 

print(john.items())
print(john.keys())
print(john.values())

# Sets -> unique elements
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

# list to set
s = set([1,2,4])

# a set cannot have duplicate values
s = {"Geeks", "for", "Geeks"}

# values of a set cannot be changed
s[1] = "Hello" # Cannot do this

# frozenset
fs = frozenset([2,4,6])

# IMPORTANT: uses a hash table to perform insertion, deletion and lookup

# removing dict items
d = {"a":1, "b":2}

del d["a"] 

d.pop("b") # removes element and returns its value

d.popitem() # removes and returns last inserted key-value pair