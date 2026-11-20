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