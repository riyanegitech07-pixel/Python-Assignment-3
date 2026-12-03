# Q44: Demonstrate copy() and direct assignment
original = [10, 20, 30]

assigned = original
copied = original.copy()

assigned.append(40)
copied.append(50)

print("Original list after direct assignment change:", original)
print("Assigned list:", assigned)
print("Copied list:", copied)
