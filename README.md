# Give Your Code a Face

## Student Information

Name: Jonathan Angmortey  

Cohort: C

Brief Chosen: Prepaid Electricity Calculator

---

## Project Description

This project is a prepaid electricity calculator that allows users to enter a top-up amount and calculate the number of electricity units purchased. The program validates user input, applies different electricity pricing bands, calculates the units purchased, displays warning messages when necessary, and confirms successful transactions.

---

## How to Run main.py

1. Open the project folder in Visual Studio Code.
2. Open 'main.py'.
3. Run the program using Python.
4. Enter a top-up amount when prompted.
5. View the results displayed in the terminal.

---

## Live App Link

App URL:https://prepaid-electricity-v0q4.bolt.host

---

## Test Results

| Test Case | Input (GH¢) | Python Output | App Output | Match? |
|------------|------------|---------------|------------|---------|
| 1 | 50 | 15.0 | 15 | Yes |
| 2 | 100 | 80.0 | 80 | Yes |
| 3 | 1000 | 1000.0 | 1000 | Yes |
| 4 | 0 | Invalid amount | Invalid amount | Yes |
| 5 | 6000 | Invalid amount | Invalid amount | Yes |

---

## Reflection

### Which parts of your Python code (calculations, conditions, input checks) can you still recognise in the app, and which disappeared or changed?

I was still able to identify key areas of my Python code within my app. For example, it still receives a top-up value, identifies which price bracket this falls into, and then works out how many units of electricity this is.Within my app, the 'input()' and 'print()' functions have been adapted so that text boxes, buttons, and screen outputs are used instead. Furthermore the comments within my Python code are not shown on my app.

### Did the app ever give a different answer from your Python? What caused it, and how did you find out?

My app gave exactly the same result as my Python program. I analysed the same recharges within each program and they produced identical outputs. This was due to the fact that my app and Python code both followed the same formula and charge ranges.And Prompt 2 played an important role in this part.

### What did the AI add that you didn't ask for? Was any of it wrong or unnecessary?

Besides what I asked the AI to generate, it also introduced additional design elements. Generally these enhanced both the appearance and usability of my app. However, some of these additions were irrelevant as they had no effect on my calculator functionality. Therefore, I only kept the features that were useful, such as the rate guide, "Why Top Up With Us?", and "Trusted Prepaid Service" sections.

### Who could actually use this app, and what would you need to change before giving it to them?

Prepaid electricity customers could use this app to estimate how many electricity units they will receive from a top-up amount. Before releasing it to real users, I would improve the design, add clearer error messages, and verify that all calculations are accurate. I would also connect the app to real prepaid electricity rates, mobile money or bank wallets of the users and customer meter information to make the results more accurate.
