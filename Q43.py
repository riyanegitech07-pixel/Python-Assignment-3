# Q43: Find the index of a specified element in a list
items = [10, 20, 30, 40, 50]
value = int(input("Enter the element to find: "))

if value in items:
    print("Index:", items.index(value))
else:
    print("Element not found.")
