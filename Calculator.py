print("--- Calculator ---")

while True:
    print("\n1. Add (+)")
    print("2. Minus (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Exit")

    choice = input("Choose a number (1-5): ")

    if choice == "5":
        print("Goodbye!")
        break

    if choice in ["1", "2", "3", "4"]:
        num1 = float(input("First number: "))
        num2 = float(input("Second number: "))

        if choice == "1":
            print("Answer:", num1 + num2)
        elif choice == "2":
            print("Answer:", num1 - num2)
        elif choice == "3":
            print("Answer:", num1 * num2)
        elif choice == "4":
            if num2 == 0:
                print("Error! Cannot divide by zero.")
            else:
                print("Answer:", num1 / num2)
    else:
        print("Wrong choice! Please enter 1 to 5.")