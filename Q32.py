# Q32: Append five elements to an existing list
items = [10, 20, 30]

for i in range(5):
    value = int(input(f"Enter element {i + 1}: "))
    items.append(value)

print("Updated list:", items)
