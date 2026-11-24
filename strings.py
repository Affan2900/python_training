# Numbers, Strings, Booleans are immutable. Reassigning the obj creates a new obj in the memory 

# strings are inherently a sequence  of unicode characters
# for example 'A' is U+0041
# which we can inspect with ord()

print("hi my name is \nAffan")

# concaenate with +

s = "ABC"
print(len(s))

# str.join() -> takes an iterable and join them into a new string
# The string on which join is called is the separator
# e.g; in following example , is the separator 
print(",".join(["Good", "Morning"]))

# To lower case
print("ABC".lower())

# To upper case
print("abc".upper())

#strip() removes whitespaces from the start and the end of a string 
print("   Hello   ".strip())

#replace() replaces a substring with another substring
print("Hello World".replace("World", "Python"))

#slicing
welcome = "Welcome to real py"
print(welcome[0:6]) # left one inclusive and right one exclusive

# "" -> simple static literal string
# f"" -> dynamic and can evalaute expressions inside

name = "Al"
print("hi {name}")

# python does not have a char dtype, instead a string of length 1 is used