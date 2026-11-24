# each line of file is terminated by a SPECIAL char called eol, by default it is '\n' 

# Difference between raw_input and input
# raw_input treats the input as a string
# str = raw_input("Enter query:")

# while input treat it as an expression and returns the result
# str = input("Enter a number:")


# Open Fn: creates a file object
# file object = open(file_name [, access_mode][, buffering])

# Close Fn: 
# fileObject.close() => removes any buffered output to the file.

# Write Fn: python strings can have binary data and not just text
# also does not add a newline char
# fileObject.write(string)

# Read Fn: params include number of bytes to be read
# fileObject.read([count])

# attributes:
# .closed()
# .mode()
# .name()

fo = open("foo.txt", "wb")
print ("Name of the file: ", fo.name)   
print ("Closed or not : ", fo.closed)
print ("Opening mode : ", fo.mode)
print ("Softspace flag : ", fo.softspace)

# File Positions
# .tell() gives us the current pointer position
# .seek(offset, from):
#   from: 1 -> current position from start
#         0 -> current position from beginning
#         2 -> current position from end
#   and based on this we can set the offset i.e; for 1 it can be psoitive,0 and negative but for 2, it can be negative or 0

# .rename()

# .remove()

# mkdir() -> creates a directory

# chdir() -> changes directory => os.chdir("/home/newdir")

# rmdir() -> removes a directory


# Exception when closing a file:
try:
    with open("geek.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError as e:
    print("Error:", e)
