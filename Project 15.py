def calculate_change(bill, paid):
    change = paid - bill
    if change < 0:
        return f"Not enough money paid! You still owe ${abs(change):.2f}"
    else:
        return f"The shopkeeper should return: ${change:.2f}"

bill = float(input("Enter the total bill amount: "))
paid = float(input("Enter the amount paid: "))

print(calculate_change(bill, paid))