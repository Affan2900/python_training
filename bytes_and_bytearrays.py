# Bytes are immutable sequences of 8-bit values 0-255

print(bytes([72,102,201,22,109]))

# Decoded converts bytes to unicode string
# Encoded converts unicode string to bytes

cafe = b"caf\xc3\xa9"
print(cafe.decode("utf-8"))

# as it is a sequence so len() and [:] slicing apply to it

# BYTES is immutable, if we want mutable sequence of bytes, then we have to use bytearray dtype

buffer = bytearray(b"ABC")
buffer[0] = 97
print(buffer)

# bytes also provide binary representation and conversion
print(b"Hello".hex()) # converts to hexadecimal string

print(bytes.fromhex("48656c6c6f")) # converts to bytes from hexadecimal string

# Converted to bytes to store and send it