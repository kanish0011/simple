# Prompt user for inputs
principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the annual interest rate (in %): "))
time = float(input("Enter the time period (in years): "))
simple_interest = (principal * rate * time) / 100
total_amount = principal + simple_interest
print(f"\n--- Results ---")
print(f"Simple Interest: ${simple_interest:.2f}")
print(f"Total Payable Amount: ${total_amount:.2f}")
