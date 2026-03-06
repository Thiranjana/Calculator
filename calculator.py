# Student Grade Calculator

# Function to get valid marks
def get_marks(subject):
    while True:
        try:
            mark = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            else:
                print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")

# Main program
while True:
    name = input("Enter student name: ")
    subject1 = get_marks("Subject 1")
    subject2 = get_marks("Subject 2")
    subject3 = get_marks("Subject 3")

    average = (subject1 + subject2 + subject3) / 3

    if average >= 75:
        grade = "A"
    elif average >= 60:
        grade = "B"
    elif average >= 40:
        grade = "C"
    else:
        grade = "Fail"

    # format name and display clean output
    formatted_name = name.strip().capitalize()
    print("\nResult:")
    print(f"Name   : {formatted_name}")
    print(f"Average: {average:.2f}")
    print(f"Grade  : {grade}\n")

    choice = input("Do you want to calculate for another student? (y/n): ")
    if choice.lower() != 'y':
        break