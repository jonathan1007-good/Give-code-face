# Jonathan Electrolight
# Prepaid Electricity Calculator

print("Jonathan Electrolight")
print("Prepaid Electricity Calculator")

# Get the top-up amount from the user
Top_up_Amount = float(input("Enter the amount you want to top-up with (GH¢): "))

# Check if the amount entered is valid
if Top_up_Amount < 1 or Top_up_Amount > 5000:
    print("Invalid amount. Please enter an amount between GH¢1 and GH¢5000.")

else:
    # Determine the rate based on the top-up amount
    if Top_up_Amount < 100:
        rate = 0.3
    elif Top_up_Amount < 1000:
        rate = 0.8
    else:
        rate = 1.0

    # Calculate units of electricity purchased
    Units_purchased = Top_up_Amount * rate

    # Warning for the user if the amount is below the minimum recommendation
    if Top_up_Amount < 100:
        print("Warning: Top-up is below the minimum recommended amount.")

    # Display the results
    print("Top-up Amount:", Top_up_Amount)
    print("Rate:", rate)
    print("Units Purchased:", Units_purchased)

    # Confirmation message
    print( "Your Top-up of GH¢",Top_up_Amount,"which is",Units_purchased,"units has been successful.")
    print("Thank you for using Jonathan Electrolight Prepaid Electricity Calculator!")
    print("Please ensure to use your electricity wisely and top-up regularly to avoid disconnection.")