# AI_USE.md

## Platform Used
Bolt.new

---

## Prompt 1

Build a simple, mobile-friendly web application called "Jonathan Electrolight Prepaid Electricity Calculator".

The application must follow these rules exactly:

- The user enters a top-up amount in Ghana Cedis (GH¢).
- If the amount is less than GH¢1 or greater than GH¢5000, display:
  "Invalid amount. Please enter an amount between GH¢1 and GH¢5000."
- If the amount is less than GH¢100, use a rate of 0.3.
- If the amount is GH¢100 or more but less than GH¢1000, use a rate of 0.8.
- If the amount is GH¢1000 or more, use a rate of 1.0.
- Calculate units purchased as:

  Units Purchased = Top-up Amount * Rate

- If the amount is less than GH¢100, display:
  "Warning: Top-up is below the minimum recommended amount."
- Display:
  - Top-up Amount
  - Rate
  - Units Purchased
  - Confirmation Message

Use these exact confirmation messages:

"Your Top-up of GH¢ [amount] which is [units purchased] units has been successful."

"Thank you for using Jonathan Electrolight Prepaid Electricity Calculator!"

"Please ensure to use your electricity wisely and top-up regularly to avoid disconnection."

Requirements:

- Mobile-friendly design
- Clean and professional appearance
- Use a blue, yellow, and white colour scheme
- Include a Calculate button
- Do not change any calculations, rates, conditions, validation rules, warning messages, or output messages
- Do not add any extra features

### Change Made

Created the first version of the web application.

---

## Prompt 2

Check the application against the following test cases and make sure the results match my Python program exactly:

- GH¢50
- GH¢100
- GH¢1000
- GH¢0
- GH¢6000

If there are any differences in calculations, validation messages, warning messages, rates, or outputs, fix them so the web application behaves exactly like the original Python program.

### Change Made

Verified the application calculations and corrected any differences between the web app and the Python program.

---

## Prompt 3

Improve the user interface while keeping all calculations, validation rules, warning messages, rates, and outputs exactly the same.

Make the application look like a professional electricity company service.

Requirements:

- Use a clean blue, yellow, and white colour scheme mix with Ghanaian colors.
- Add a clear heading:
  - "Jonathan Electrolight"
  - "Prepaid Electricity Calculator"
- Make the Calculate button more prominent.
- Ensure the page looks good on both mobile phones and computers.
- Do not change any calculations or business rules.

### Change Made

Improved the appearance, layout, and responsiveness of the application while keeping the original functionality unchanged.

---

## Prompt 4

Improve the results section of the application.

Requirements:

- Display the results in a clear card or box.
- Clearly label:
  - Top-up Amount
  - Rate
  - Units Purchased
- Make the confirmation message stand out.
- Keep the warning message visible when applicable.
- Display the warning message in red and bold with a warning icon if possible.
- Do not change any calculations, rates, validation rules, warning messages, or outputs.
- The app must still produce exactly the same results as the original Python program.

### Change Made

Improved the presentation of results and made warning messages more visible.

---

## Prompt 5

Perform a final review of the application and improve the user experience without changing any calculations or business rules.

Requirements:

- Ensure all text is clear and easy to read.
- Improve spacing and alignment of all elements.
- Make the input field and Calculate button easy to use on mobile devices.
- Ensure warning and error messages are clearly visible.
- Verify that all calculations, rates, validation checks, and output messages match the original Python program exactly.
- Keep the design professional and consistent with the blue, yellow, and white colour scheme.
- Add real-time input validation so users immediately know if an amount is valid or invalid.
- After the user enters an amount and clicks Calculate,display the calculated results and require the user to click a Confirm button before the transaction is completed.
- The confirmation section should display:
  - Top-up Amount
  - Rate
  - Units Purchased
  - Warning message (if applicable)
- If the user changes the amount, clear the previous calculation and require a new calculation.
- Add the minimum top-up amount
- Do not add any new business rules or features beyond the confirmation step.

### Change Made

Improved readability, accessibility, input validation, and user experience by adding a confirmation step before completing the transaction while preserving the original program logic.
