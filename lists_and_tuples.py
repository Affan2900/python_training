# mutable comma separated sequence of items
# Can have different dtypes

numbers = [0,1,2,3,4]
new_list = numbers[0:3] # left one inclusive and right one exclusive

print(new_list)

# List concatenation
numbers2 = [5,6,10,0.8,9]

test = numbers + numbers2

test.sort(reverse=True)

print(test)

# Tuples
# immutable comma separated sequence of items

tuples = (0,1,2,3,4)

print(tuples[1:2])

print(type((1))) # if not comma separated then it is an int
print(type((1,))) # this is a tuple

# can concatenate as well -> tuple1 + tuple2

# Convert tuple to list and vice versa

new_list = list(tuples)
new_tuple = tuple(new_list)

print(new_list)
print(new_tuple)

brand_new_tuple = ('a','a', 'b', 'a')

print(brand_new_tuple.count('a'))

# del and element of the list
# del list1[1]

# Repetiion:
['e'] * 4 # [ 'e', 'e', 'e', 'e']

# Adding elements in List
# .append() adds at end
# .insert() adds at an index
list2.insert(10,2)
print(list2)

# remove ele from a list
# .remove() first occurance
# .pop() at an index or the last element

# Copy without reference
new_list = list1.copy()

# tuple can be created without parenthesis:
tup = 10, 20, 30

# create tuple using a tuple creator
numbers = [1,2,3]
tup = tuple(numbers)

# Accessing elements of a tuple
print(tup[0])
print(tup[-2])

# Tuple Unpacking
person = ('Affan', 23, 'Lahore')
name, age, city = person