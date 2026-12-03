# Q31: Insert an element at a specified position
items = [10, 20, 40, 50]
value = int(input("Enter the value to insert: "))
position = int(input("Enter the index position: "))

if 0 <= position <= len(items):
    items.insert(position, value)
    print("Updated list:", items)
else:
    print("Invalid position.")
