# -----------------------------------------------
# CODSOFT Python Internship - Task 2: Calculator
# Created by: Siri
# -----------------------------------------------

def calculator():
    print("=====================================")
    print("       Welcome to CodSoft Calculator ")
    print("=====================================")

    while True:
        # Step 1: Take user input for numbers
        try:
            num1 = float(input("\nEnter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("❌ Invalid input! Please enter numbers only.")
            continue

        # Step 2: Show operation menu
        print("\nSelect operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Modulus (%)")
        print("6. Power (**)")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ")

        # Step 3: Perform calculation
        if choice == '1':
            print(f"✅ Result: {num1} + {num2} = {num1 + num2}")
        elif choice == '2':
            print(f"✅ Result: {num1} - {num2} = {num1 - num2}")
        elif choice == '3':
            print(f"✅ Result: {num1} * {num2} = {num1 * num2}")
        elif choice == '4':
            if num2 != 0:
                print(f"✅ Result: {num1} / {num2} = {num1 / num2}")
            else:
                print("⚠️ Error: Division by zero is not allowed.")
        elif choice == '5':
            print(f"✅ Result: {num1} % {num2} = {num1 % num2}")
        elif choice == '6':
            print(f"✅ Result: {num1} ** {num2} = {num1 ** num2}")
        elif choice == '7':
            print("\n👋 Thanks for using CodSoft Calculator. Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please select a valid option (1–7).")

        # Step 4: Continue or stop
        again = input("\nDo you want to perform another calculation? (yes/no): ").lower()
        if again != 'yes':
            print("\n👋 Thanks for using CodSoft Calculator. Goodbye!")
            break


# Run the calculator
calculator()
