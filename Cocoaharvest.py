# Question 3 : Cocoa Farm Yield Estimator
print("......................Welcome! To Bright's Cocoa Farm Yield Estimator............................\n")
 
while True:
    number_of_bags_harvested = int(input("Please enter the number of cocoa bags harvested: \n"))

    basic_income = number_of_bags_harvested * 850.00
    if number_of_bags_harvested < 0:
        print("Invalid input. Number of bags harvested cannot be negative.\n")
        continue
    if number_of_bags_harvested > 100:
        bonus =  2000.00
        print("Chale! You get bonus oo!\n")
    else:
        bonus =  0.00 
        print("No bonus this time. Work harder next season!\n")
    total_income = basic_income + bonus 
    print(f"Your total income from harvesting {number_of_bags_harvested} bags of cocoa is GHS {total_income:.2f}.\n")

    again = input("Do you want to estimate another yield? (yes/no): ").lower()
    if again == "no":
        print("\nOkay! See you next time. Bye! ")
        break   
    else:
        print("\nOkay! Let's go again...\n")
print("......................Thank you for using Bright's Cocoa Farm Yield Estimator............................")