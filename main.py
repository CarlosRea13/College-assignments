# function to find the average marks 
def find_average_marks(marks):
    sum_of_marks = sum(marks)
    total_subjects = len(marks)
    average_marks = sum_of_marks / total_subjects
    return average_marks

marks = [55, 64, 75, 80, 34]
average_marks = find_average_marks(marks)
print("Your average mark is:", average_marks)


