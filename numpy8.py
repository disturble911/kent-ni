import numpy as np

scores = np.array([
    [90, 80, 70, 60],
    [85, 75, 65, 55],
    [95, 85, 75, 65],
    [80, 70, 60, 50],
    [88, 78, 68, 58],
    [92, 82, 72, 62],
    [89, 79, 69, 59],
    [91, 81, 71, 61],
    [87, 77, 67, 57],
    [93, 83, 73, 63],
])

#shape tells us how many rows and columns we have
print("Shapes: ", scores.shape)

#ndim tells us how many dimensions we have
print("Dimensions: ", scores.ndim)

#size tells us how many total elements we have in the array
print("Size: ", scores.size)

#dtype tells us the data type of the elements in the array
print("Data type: ", scores.dtype)

#axis=1 means we want to calculate the mean across the columns (for each student)
student_average = np.mean(scores, axis=1) 



print("Student Averages: ", student_average)