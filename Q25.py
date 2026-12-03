# Q25: Check whether two strings are equal, ignoring case
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

if str1.casefold() == str2.casefold():
    print("Strings are equal (ignoring case).")
else:
    print("Strings are not equal.")
