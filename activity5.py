# Import the numpy library and use the short name 'np'
import numpy as np

# Create an empty line for readability
# Create a 2D array (two dimensional) using numpy
arr2d = np.array([
    # First row with numbers 1, 2, 3
    [1, 2, 3],
    # Second row with numbers 4, 5, 6
    [4, 5, 6],
    # Third row with numbers 7, 8, 9
    [7, 8, 9]
])

# Create an empty line for readability
# Create an empty line for readability
# Get the last column from the 2D array and store it in a variable called array
array = arr2d[:, -3] 
# Print the text and show the original 2D array
print("Original 2D array: \n", arr2d) 
# Print the text and show the column that was extracted
print("first column", array) 