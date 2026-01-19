# 🍴 Restaurant Billing Automation System
A robust Python application designed to streamline the ordering and billing process for small to medium-sized diners.

## 🚀 How it Works (Project Logic)
The system operates on a continuous feedback loop using the following flow:
1. **Interactive Menu:** Displays a list of available food items with their prices.
2. **Order Capture:** Takes user input for 'Choice' and 'Quantity'.
3. **Dynamic List Storage:** Stores selected items in a list to generate a final receipt.
4. **Automated Calculation:** Uses an accumulator logic to calculate the `sum` based on item rates and user quantities.
5. **Session Management:** Uses a `while` loop to allow customers to "Order More" until they choose to exit.

## 💻 Tech Stack
* **Language:** Python 3.x
* **Core Logic:** Conditional Statements (If-Elif-Else), Loops (While), List Management (append), and String Formatting.

## 📊 Sample Output
Based on the execution:
- **Selected:** Fries (Qty: 3), Pizza (Qty: 5)
- **Calculation:** (50 * 3) + (200 * 5) = 1150
- **Final Result:** Structured Bill with "Total Price: 1150"
