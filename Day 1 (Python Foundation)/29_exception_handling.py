"""Exception handling in Python is a mechanism that catches and manages runtime errors so your program doesn't crash unexpectedly.
Instead of stopping the entire script when something goes wrong (like dividing by zero or typing text instead of a number), Python lets you intercept the error and run a backup plan using try, except, else, and finally.

The 4 Core Keywords

• try: Put the risky code that might cause an error inside this block.
• except: Runs only if an error occurs inside the try block.
• else (optional): Runs only if the try block succeeds with zero errors.
• finally (optional): Runs no matter what (whether an error happened or not)—great for cleanup tasks like closing files or database connections.
"""

# Practical Example: ATM Withdrawal / Division Calculator
try:
    amount = int(input("Enter total bill amount: "))
    people = int(input("Enter number of people splitting the bill: "))
    
    # Risky line: might raise ZeroDivisionError if people == 0
    share = amount / people

except ValueError:
    # Runs if the user types letters (e.g., "abc") instead of numbers
    print("Invalid input! Please enter numbers only.")

except ZeroDivisionError:
    # Runs if the user enters 0 for people
    print("Error! You cannot split a bill among 0 people.")

except Exception as e:
    # Catch-all for any other unexpected error, storing the message in 'e'
    print(f"Something went wrong: {e}")

else:
    # Runs ONLY if no errors occurred above
    print(f"Each person needs to pay: {share}")

finally:
    # Always runs at the very end
    print("Thank you for using the bill splitter!")

"""
How It Works in Different Scenarios

1. User enters 1000 and 4: try succeeds → skips all except blocks → else prints 250.0 → finally prints the thank-you message.
2. User enters 1000 and 0: ZeroDivisionError triggers → jumps straight to except ZeroDivisionError → skips else → finally still runs.
3. User enters "hello": ValueError triggers → jumps straight to except ValueError → skips else → finally still runs.
"""
"""
Raising Your Own Errors (raise)

You can also intentionally trigger an error when a custom business rule is broken (like withdrawing more money than your balance):"""

balance = 5000
withdraw = 7000

if withdraw > balance:
    raise ValueError("Insufficient funds in your account!")
