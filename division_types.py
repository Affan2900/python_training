# True Division -> always float
print(9/2)

# Floor Division -> always int, Type coercion happens upward so
# in 7.5 // 2 -> 2 is converted to 2.0 before division and then result rounded to whole number
print(9//2)



# Convert a Complex number to a Float
c = complex(1,2)

# print(float(c)) # got error as arg should be a number or string

print(int(2.3))
#print(int("2.3")) # got invalid base 10 error
print(int("3")) # works fine

print(float(c.real))

# in Python, Variables are name and not boxes
a = [1,2,3]
b = a # here b is just pointing at a and not a copy
a.append(5)
# print(a is b) # True
x = [1,2]
y = [1,2]

# x == y # True
# print(x is y)  # False