# [] is falsy 
print(bool([]))

# Other examples of Falsy Values: "", set(), (), {}, None, Fraction(0,1), instance where __bool__()

# Type Aliases
# alternative names for existing types
# e.g;
Number = int | float
Coordinate = tuple[float,float]
Path = list[Coordinate]

# Mypy is a static type annoation checker


# STATEMENTS are there to perform an action, while EXPRESSIONS produce a value
# = is a statement operator, while := (walrus operator), assigns a value

# Uses if, else as TERNARY operator

# and, or and not are Logical Operators which act on Truthy and Falsy values
# While & and | are bitwise And and Or

# Multiplication and Additions operators ahve higher precedence than Bitwise operators

