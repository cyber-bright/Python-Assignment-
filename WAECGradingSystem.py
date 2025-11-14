# Question 2 : WAEC Grading System
print("......................Welcome! To Bright's WAEC Grading System............................\n")

while True:

    score = float(input("Please enter your score for me to access your grade: \n"))

    if score < 0 or score > 100:
        print("Invalid score. Score cannot be negative or greater than hundred.\n")
    elif score >= 80:
         print("Your grade is A.\n")
    elif score >= 70:
         print("Your grade is B.\n") 
    elif score >= 60:
        print("Your grade is C.\n")
    elif score >= 50:
        print("Your grade is D.\n")
    elif score >= 40:
        print("Your grade is E.\n") 
    else:
        print("Your grade is F.\n")     

    again = input("Do you want to check another score? (yes/no): ").lower()
    if again == "no":
        print("\nOkay! See you next time. Bye! ")
        break
    else:
        print("\nOkay! Let's go again...\n")
    print("......................Thank you for using Bright's WAEC Grading System............................")