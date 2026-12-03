# Q33: Delete an element using remove()
items = [10, 20, 30, 40, 50]
value = int(input("Enter the value to remove: "))

if value in items:
    items.remove(value)
    print("Updated list:", items)
else:
    print("Element not found.")
