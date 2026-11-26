name = input("Enter your name: ")
department = input("Enter your department: ")
def score_to_grade(score):
    if score >= 70:
        return "A", 5
    elif score >= 60:
        return "B", 4
    elif score >= 50:
        return "C", 3
    elif score >= 45:
        return "D", 2
    elif score >= 40:
        return "E", 1
    else:
        return "F", 0
def get_class_of_degree(gpa):
    if gpa >= 4.50:
        return "First Class"
    elif gpa >= 3.50:
        return "Second Class Upper"
    elif gpa >= 2.40:
        return "Second Class Lower"
    elif gpa >= 1.50:
        return "Third Class"
    elif gpa >= 1.00:
        return "Pass"
    else:
        return "Fail"
def ask_score():
    while True:
        try:
            score = float(input("Score (0 - 100): "))
        except ValueError:
            print("Error: please type a number.")
            continue

        if 0 <= score <= 100:
            return score
        print("Error: score must be between 0 and 100.")
courses = int(input("How many courses are you offering? "))

total_units = 0
total_points = 0
for number in range(1, courses + 1):
    print("\nCourse", number)
    code = input("Course code (e.g. CSC 101): ")
    units = int(input("Credit unit (e.g. 3): "))
    score = ask_score()

    grade, point = score_to_grade(score)
    print("Grade:", grade, "| Grade Point:", point)

    total_units = total_units + units
    total_points = total_points + (units * point)
gpa = total_points / total_units
degree_class = get_class_of_degree(gpa)
print("\n===== SEMESTER RESULT =====")
print("Name:", name)
print("Department:", department)
print("Total Credit Units:", total_units)
print("Total Grade Points:", total_points)
print("GPA:", round(gpa, 2))
print("Class of Degree:", degree_class)
with open("gpa_results.txt", "a") as file:
    file.write("Name: " + name + "\n")
    file.write("Department: " + department + "\n")
    file.write("Total Credit Units: " + str(total_units) + "\n")
    file.write("Total Grade Points: " + str(total_points) + "\n")
    file.write("GPA: " + str(round(gpa, 2)) + "\n")
    file.write("Class of Degree: " + degree_class + "\n\n")
def main():
    # Steps 1, 5, 6, 7 and 8 go here (indented)
    ...

main()