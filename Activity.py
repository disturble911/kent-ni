import numpy as np  

#1) Create a array of 5 students in a subject
scores = np.array([90, 85, 80, 60, 95])

#2) print the rows and colums
print("Shapes:", scores.shape)

#3) print the date type of the array
print("Data type:", scores.dtype)

#4) print the average score of the students
print("score:", scores.mean())

#5) add 5 scores  to each student's score
scores = scores + 5
print(scores)

#6) print the highest score and lowest score of the students
print("Highest score:", scores.max())
print("Lowest score:", scores.min())

#7) print the first and last student's scores
print("First student's scores:", scores[0])
print("Last student's scores:", scores[-1])

#8) This will be the passed and failed students
passed = np.sum(scores >= 75, axis=0)
failed = np.sum(scores < 75, axis=0)

#9) printing the number of students who passed and failed
print("Number of students who passed:", passed)
print("Number of students who failed:", failed)