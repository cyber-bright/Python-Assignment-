# Question 1 : Trotro fare Calculator
print("......................Welcome! To Bright's Trotro Fare Calculator............................\n")

while True:
    route = str(input("Chale where you dey go sef? Madina, Kasoa or Tema?  \n")).title()
    number_of_passengers = int(input("Chale! How many you be? Make I write am for my head oo : \n"))

    if route == "Madina":
        fare_per_person = 5.00
    elif route == "Kasoa":
        fare_per_person = 10.00
    elif route == "Tema":
        fare_per_person = 8.00
    else:   
        fare_per_person = 0
        print("Chale! That route no dey oo. Abeg try again.\n")
    total_fare = fare_per_person * number_of_passengers
    if fare_per_person != 0:
        print(f"Chale! The total fare to {route} for {number_of_passengers} people be GHS {total_fare:.2f}.\n")  

    again = input("You want make I calculate another fare for you? (yes/no): ").lower()
    if again == "no":
        print("\nOkay! See you next time. Bye! ")
        break
    else:
        print("\nOkay! Let's go again...\n")

print("......................Thank you for using Bright's Trotro Fare Calculator............................")



