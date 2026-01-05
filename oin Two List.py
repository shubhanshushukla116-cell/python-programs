# Program 5: Join two lists
list1 = [1, 2, 3]
list2 = [4, 5, 6]

# Using append
list_append = list1.copy()
list_append.append(list2)
print("Using append:", list_append)

# Using extend
list_extend = list1.copy()
list_extend.extend(list2)
print("Using extend:", list_extend)

# Using +
list_plus = list1 + list2
print("Using + operator:", list_plus)
