# Q37: Find the second-largest element in a list
numbers = [12, 45, 7, 45, 30, 18]
unique_numbers = sorted(set(numbers))

if len(unique_numbers) >= 2:
    print("Second-largest element:", unique_numbers[-2])
else:
    print("A second-largest distinct element does not exist.")
