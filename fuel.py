print("......................Welcome to Bright's GOIL Fuel Station Calculator............................\n")

while True:
    # Ask for the number of litres
    litres = float(input("Please enter the number of litres you want to buy: \n"))

    # Price per litre
    price_per_litre = 12.50

    # Calculate total cost
    total = litres * price_per_litre

    # Apply discount if more than 50 litres
    if litres > 50:
        discount = total * 0.05
        final_total = total - discount
        print(f"\nYou bought {litres} litres. Total before discount: GHS {total:.2f}")
        print(f"Discount applied (5%): GHS {discount:.2f}")
    else:
        final_total = total
        print(f"\nYou bought {litres} litres. No discount applied.")

    # Print final amount
    print(f"Total amount to pay: GHS {final_total:.2f}\n")

    # Ask if user wants to calculate again
    again = input("Do you want to calculate for another purchase? (yes/no): ").strip().lower()
    if again == "no":
        print("\nThank you for using Bright's Fuel Station Calculator. Goodbye!")
        break
    else:
        print("\nLet's calculate again...\n")

