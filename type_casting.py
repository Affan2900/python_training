# Implicit Type Conversion
# performed by python interpreter
# Python avoids loss of data
int_num, float_num = 10, 90.0
print(int_num + float_num) # will be of type float

# Explicit Type Conversion
# also called Type Casting, loss of data may occur
# user convert data type to a required data type
print(int(False)) # 0
print(int("3")) # 3