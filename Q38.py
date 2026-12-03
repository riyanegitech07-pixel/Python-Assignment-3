# Q38: Remove duplicate elements from a list
items = [10, 20, 10, 30, 20, 40, 30]
unique_items = []

for item in items:
    if item not in unique_items:
        unique_items.append(item)

print("List without duplicates:", unique_items)
