from calculator_logic import (
    calculate_quantity,
    calculate_price
)

print("🧮 SMART SHOPPING CALCULATOR")
print("1. Calculate quantity for given money")
print("2. Calculate price for given quantity")

choice = int(input("Enter your choice (1 or 2): "))

price = float(input("Enter given price (₹): "))
quantity = float(input("Enter given quantity: "))
unit = input("Enter unit (kg/g/l/ml): ").lower()

if choice == 1:
    money = float(input("Enter money you want to pay (₹): "))

    final_qty, final_unit = calculate_quantity(
        price, quantity, unit, money
    )

    print(f"\n✅ You will get {final_qty:.2f} {final_unit}")

elif choice == 2:
    wanted_qty = float(input("Enter quantity you want: "))

    final_price, qty, unit_out = calculate_price(
        price, quantity, unit, wanted_qty
    )

    print(f"\n✅ You need to pay ₹{final_price:.2f} for {qty:.2f} {unit_out}")

else:
    print("❌ Invalid choice")
