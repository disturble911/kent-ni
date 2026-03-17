import numpy as np

arr2d = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
#1;3 are rows and -2;3 are columns
slice_rows = arr2d[1:3, 0:2] #slicing the last 2 rows and the first 2 columns
print("Original 2D array: \n", arr2d) #Creating a 2D numpy array
print("first two rows", slice_rows) # Slicing the last 2 rows and the first 2 columns


#print only 3, 6, 9
slice_rows2 = arr2d[0:3, 2:] 
print(slice_rows2)

slice_rows3 = arr2d[:, -1:]
print(slice_rows3)

