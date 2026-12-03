# Q49: Demonstrate tuple immutability and create a modified tuple using concatenation
original = (10, 20, 30)
print("Original tuple:", original)

# Tuples cannot be changed directly, so create a new tuple.
modified = original[:1] + (99,) + original[2:]

print("Modified tuple:", modified)
