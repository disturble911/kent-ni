import numpy as np

arr = np.array([1, 2, 3, 4, 5])
print("Original array: ", arr) #Creating a numpy array

number = arr[1:4] #slicing the array from index 1 to index 3
print("Sliced array: ", number)

number = arr[0:3] #slicing the first 3 elements
print("Slice the first 3 elements: ", number)