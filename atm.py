
# Simple ATM Simulation Project

account_number = "1234567890"
correct_pin = "1234"
balance = 5000

print("================================")
print("       WELCOME TO ATM")
print("================================")

entered_pin = input("Enter your 4-digit PIN: ")

if entered_pin == correct_pin:

    print("\nLogin Successful!")

    while True:
        print("\n========= ATM MENU =========")
        print("1. Balance Enquiry")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Your current balance is Rs.", balance)

        elif choice == "2":
            amount = float(input("Enter deposit amount: "))

            if amount > 0:
                balance += amount
                print("Amount deposited successfully!")
                print("Updated balance: Rs.", balance)
            else:
                print("Enter a valid amount.")

        elif choice == "3":
            amount = float(input("Enter withdrawal amount: "))

            if amount <= 0:
                print("Enter a valid amount.")
            elif amount <= balance:
                balance -= amount
                print("Please collect your cash.")
                print("Remaining balance: Rs.", balance)
            else:
                print("Insufficient balance!")

        elif choice == "4":
            print("Thank you for using our ATM!")
            break

        else:
            print("Invalid choice! Try again.")

else:
    print("Incorrect PIN! Access Denied.")
