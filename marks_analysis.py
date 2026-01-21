import numpy as np

# Student marks data
# Rows = Students, Columns = Subjects (Math, Science, English)
marks = np.array([
    [70, 75, 80],
    [88, 92, 85],
    [55, 58, 60],
    [90, 93, 91],
    [65, 70, 68]
])

print("Student Marks:\n", marks)

# Average marks per student
student_avg = marks.mean(axis=1)
print("\nAverage Marks per Student:")
print(student_avg)

# Subject-wise average
subject_avg = marks.mean(axis=0)
print("\nSubject-wise Average:")
print(subject_avg)

# Highest marks
highest_marks = marks.max()
print("\nHighest Marks in Class:", highest_marks)

# Lowest marks
lowest_marks = marks.min()
print("Lowest Marks in Class:", lowest_marks)

# Topper (student with highest average)
topper_index = np.argmax(student_avg)
print("\nTopper Student Index:", topper_index)
print("Topper Average Marks:", student_avg[topper_index])