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
