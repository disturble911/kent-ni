import numpy as np

arr = np.array([100, 200, 300, 400, 500])

slice = arr[-3:] #slicing the last 3 elements
slice1 = arr[3:]

print("Original array: ", arr) #Creating a numpy array
print("Sliced array: ", slice) # Slicing the last 3 elements
print("Sliced array: ", slice1) # Slicing the first 3 elements