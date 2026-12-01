students= (int(input("Enter the total number of students: ")))
numbers= int(input("Enter the total number of subjects or scores to be filled "))
all_scores=[]

for i in range (students):
    student_scores=[]

    for j in range(numbers):
        score=float(input(f"Enter the score {j+1} for student {i+1}: "))
        student_scores.append(score)

    all_scores.append(student_scores)


for i in range(students):
    total = sum(all_scores[i])
    average= total/numbers

    if average >= 90:
       grade = "A"

    elif average >= 80:
        grade ="B"

    elif average >= 70:
        grade ="C"

    elif average >= 60:
        grade= "D"

    elif average < 60:
        grade = "F"

    print(f"student {i+1}: Total = {total}, average = {average:.2f}, grade = {grade}")

    



