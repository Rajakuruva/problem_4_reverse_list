# Method1: Using General loop condition
def reverse_list(array):
    len_array = len(array)
    if len_array==0 or len_array==1:
        return array
    res = []                                     # O(1)
    for value in range(-1, -(len_array+1), -1):    # O(n)
        res.append(array[value])                 # O(1)
    return res

array_1 = [1, 2, 3, 4, 5]
array_2 = [12]
array_3 = []
array_4 = [1, 2, 2, 1]
array_5 = ["Test", 12, True, 2+4j]
array_6 = ["App", "Test_app", "ABC"]
array_7 = ["Test", (12,123,431)]
array_8 = [{12, "Test"}, {"Test": 12, "ABC":34}, (12, 23)]

print("Case1: Reverse list :", reverse_list(array_1))
print("Case2: Reverse list :", reverse_list(array_2))
print("Case3: Reverse list :", reverse_list(array_3))
print("Case4: Reverse list :", reverse_list(array_4))
print("Case5: Reverse list :", reverse_list(array_5))
print("Case6: Reverse list :", reverse_list(array_6))
print("Case7: Reverse list :", reverse_list(array_7))
print("Case8: Reverse list :", reverse_list(array_8))

# Method1: Time and Space Complexity
# Space = O(n)
# Time: O(n)

# Method2: Using Slicing
def reverse_list_slicing(array):
    return array[::-1]

slice_array_1 = [1, 2, 3, 4, 5]
slice_array_2 = [12]
slice_array_3 = []
slice_array_4 = [1, 2, 2, 1]
slice_array_5 = ["Test", 12, True, 2+4j]
slice_array_6 = ["App", "Test_app", "ABC"]
slice_array_7 = ["Test", (12,123,431)]
slice_array_8 = [{12, "Test"}, {"Test": 12, "ABC":34}, (12, 23)]

print("Case1: Reverse list :", reverse_list_slicing(slice_array_1))
print("Case2: Reverse list :", reverse_list_slicing(slice_array_2))
print("Case3: Reverse list :", reverse_list_slicing(slice_array_3))
print("Case4: Reverse list :", reverse_list_slicing(slice_array_4))
print("Case5: Reverse list :", reverse_list_slicing(slice_array_5))
print("Case6: Reverse list :", reverse_list_slicing(slice_array_6))
print("Case7: Reverse list :", reverse_list_slicing(slice_array_7))
print("Case8: Reverse list :", reverse_list_slicing(slice_array_8))

# Method2: Time and Space Complexity
# Space = O(1)
# Time: O(n)

# Method3: Using Built_in Method
def reverse_list_builtin(array):
    array.reverse()
    return array

built_array_1 = [1, 2, 3, 4, 5]
built_array_2 = [12]
built_array_3 = []
built_array_4 = [1, 2, 2, 1]
built_array_5 = ["Test", 12, True, 2+4j]
built_array_6 = ["App", "Test_app", "ABC"]
built_array_7 = ["Test", (12,123,431)]
built_array_8 = [{12, "Test"}, {"Test": 12, "ABC":34}, (12, 23)]

print("Case1: Reverse list :", reverse_list_builtin(built_array_1))
print("Case2: Reverse list :", reverse_list_builtin(built_array_2))
print("Case3: Reverse list :", reverse_list_builtin(built_array_3))
print("Case4: Reverse list :", reverse_list_builtin(built_array_4))
print("Case5: Reverse list :", reverse_list_builtin(built_array_5))
print("Case6: Reverse list :", reverse_list_builtin(built_array_6))
print("Case7: Reverse list :", reverse_list_builtin(built_array_7))
print("Case8: Reverse list :", reverse_list_builtin(built_array_8))

# Method3: Time and Space Complexity
# Space = O(n)
# Time: O(n)