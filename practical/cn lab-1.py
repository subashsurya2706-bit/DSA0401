import numpy as np

student_scores = np.array([
    [85, 78, 92, 88],
    [90, 82, 85, 80],
    [75, 88, 89, 84],
    [95, 90, 91, 86]
])


subjects = ['Math', 'Science', 'English', 'History']


averages = np.mean(student_scores, axis=0)


highest = np.argmax(averages)

print("Subject-wise Average Marks:")
for i in range(4):
    print(subjects[i], ":", averages[i])

print("Highest Average Subject:", subjects[highest])
print("Highest Average Marks:", averages[highest])
