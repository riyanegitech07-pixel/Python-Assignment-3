# Q34: Delete an element from a specified index using pop()
items = [10, 20, 30, 40, 50]
position = int(input("Enter the index to delete: "))

if 0 <= position < len(items):
    removed = items.pop(position)
    print("Removed element:", removed)
    print("Updated list:", items)
else:
    print("Invalid index.")
