# Jonathan Electrolight

# Prepaid Electricity Calculator

START

Display "Jonathan Electrolight"

Display "Prepaid Electricity Calculator"

Ask user to enter the amount they want to top-up 

IF top-up amount is less than 1 OR greater than 5000
    Display "Invalid amount. Please enter an amount between GH¢1 and GH¢5000."

ELSE

    IF top-up amount is less than 100
        Set rate to 0.3

    ELSE IF top-up amount is less than 1000
        Set rate to 0.8

    ELSE
        Set rate to 1.0

    Calculate units purchased = top-up amount * rate

    IF top-up amount is less than 100
        Display "Warning: Top-up is below the minimum recommended amount."

    Display top-up amount
    Display rate
    Display units purchased

    Display confirmation message:
    "Your top-up has been successful."

    Display thank you message
    Display an advice message

END