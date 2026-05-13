# 1. Write a program to remove the item present at index 4 and add it to the 2nd
# position and at the end of the list.
# items = [3,5,7,9,11,13]


# items = [3,5,7,9,11,13]
# a=items.pop(4)
# print(items)
# items.insert(2,a)
# print(items)
# items.append(a)
# print(items)


# # 2. Given two sets
# # first_set = {23, 42, 65, 57, 78, 83, 29}
# # second_set = {57, 83, 29, 67, 73, 43, 48}
# # Write a code to identify their intersection. Remove these common elements 
# # specifically from the first_set.

# first_set = {23, 42, 65, 57, 78, 83, 29}
# second_set = {57, 83, 29, 67, 73, 43, 48}
# common_elements=first_set.intersection(second_set)
# difference=first_set.difference(common_elements)
# if common_elements:
#     print(difference)
# else:
#     print('NO ANY COMMON NUMBERS!!!!')


# 3. Write a program to determine if first_set is a subset or superset of second_set. If a
# relationship is found, delete all elements from the set that is identified as the
# subset.
# first_set = {27, 43, 34}
# second_set = {34, 93, 22, 27, 43, 53, 48}
# first_set = {27, 43, 34}
# second_set = {34, 93, 22, 27, 43, 53, 48}

# if first_set.issubset(second_set):
#     print("first_set is a subset of second_set")
    
#     first_set.clear()
    
#     print("After deleting elements:")
#     print("first_set =", first_set)

# elif first_set.issuperset(second_set):
#     print("first_set is a superset of second_set")
    
#     second_set.clear()
    
#     print("After deleting elements:")
#     print("second_set =", second_set)

# else:
#     print("No subset or superset relationship found")


#     4. Given a dictionary month containing names and numerical values, write a script
# to extract all values and store them in a list. Ensure the final list contains no
# duplicate values.
# month = {'jan': 47, 'feb': 52, 'march': 47, 'April': 44, 'May': 52, 'June': 53,
# 'july': 54, 'Aug': 44, 'Sept': 54}

# month = {'jan': 47, 'feb': 52, 'march': 47, 'April': 44, 'May': 52, 'June': 53, 'july': 54, 'Aug': 44, 'Sept': 54}

# values_list = list(set(month.values()))

# print(values_list)


# 5. Write a code to remove duplicates from a list and create a tuple and find the
# minimum and maximum number
# sample_list = [87, 45, 41, 65, 94, 41, 99, 94]

sample_list = [87, 45, 41, 65, 94, 41, 99, 94]
New_list=tuple(set(sample_list))
print(New_list)
print(f"Tuple: {New_list}")
print(f"Minimum number: {min(New_list)}")
print(f"Maximum number: {max(New_list)}")

