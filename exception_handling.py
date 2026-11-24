# The try block lets you test a block of code for errors.

# The except block lets you handle the error -> can add multiple except blocks as well

# The else block lets you execute code when there is no error.

# The finally block lets you execute code, regardless of the result of the try- and except blocks.

try:
  print(x)
except:
  print("Something went wrong")
finally:
  print("The 'try except' is finished")

# We can also catch specific exceptions

# if lets say the Except block contains a specific exception
# name like NameError but we do not get this error in our try block but instead some other error, so 
# this exception block will be skipped
