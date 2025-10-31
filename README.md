#  Problem 4: Reverse a List

---

##  Problem Statement
Write a Python program to **reverse a list**.  
Implement the solution using **three different methods**:
1. Using a loop  
2. Using slicing  
3. Using the built-in `reverse()` method  

---

##  Approach

###  Method 1: Using a Loop
1. Check if the list is empty or has a single element  
2. Initialize an empty list `res`  
3. Traverse the original list from the end to the start using a negative index  
4. Append each element to the new list  
5. Return the reversed list  

---

###  Time & Space Complexity
- **Time Complexity:** O(n)  
- **Space Complexity:** O(n)

---

###  Code
```python
def reverse_list(array):
    len_array = len(array)
    if len_array == 0:
        return "Please provide a valid array"
    if len_array == 1:
        return array
    res = []
    for value in range(-1, -(len_array+1), -1):  # O(n)
        res.append(array[value])
    return res
```

---
### Method 2: Using Slicing

Python supports list slicing, which can easily reverse a list with:
```python
array[::-1]
```
---
###  Time & Space Complexity
- **Time Complexity:** O(n)  
- **Space Complexity:** O(1)

---
### Method 3: Using Build-in method
The reverse() method reverses the list in-place, modifying the original list.

---
###  Time & Space Complexity
- **Time Complexity:** O(n)  
- **Space Complexity:** O(1)

---

```python
def reverse_list_builtin(array):
    array.reverse()  # modifies original list
    return array
```
