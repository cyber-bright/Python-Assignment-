print("......................Welcome to Bright's EC Voting Eligibility Checker............................\n")

while True:
    
    name = input("Please enter your full name: \n").title()
    age = int(input(f"{name}, please enter your age: \n"))
    nationality = input("Please enter your nationality: \n").lower()

    if age >= 18 and nationality == "ghanaian":
        print(f"{name}, you are eligible to vote.\n")
    else:
        print(f"Sorry {name}, you are not eligible to vote.\n")

    again = input("Do you want to check another person? (yes/no): ").lower()
    if again == "no":
        print("\nThank you for using Bright's EC Voting Eligibility Checker. Goodbye!")
        break
    else:
        print("\nLet's check another person...\n")
print("......................Thank you for using Bright's EC Voting Eligibility Checker............................")