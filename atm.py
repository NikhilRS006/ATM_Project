
# ATM SIMULATION PROJECT

balance = 5000.0
correct_pin = "1234"

print("================================")
print("       WELCOME TO ATM")
print("================================")

# PIN Authentication
entered_pin = input("Enter your 4-digit PIN: ")

if entered_pin == correct_pin:

    print("\nLogin Successful!")

    while True:

        print("\n========== ATM MENU ==========")
        print("1. Balance Enquiry")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        print("==============================")

        choice = input("Enter your choice: ")

        # Balance Enquiry
        if choice == "1":
            print("\nCurrent Balance: Rs.", balance)

        # Deposit Money
        elif choice == "2":
            try:
                amount = float(input("Enter deposit amount: "))

                if amount > 0:
                    balance += amount
                    print("\nDeposit Successful!")
                    print("Deposited Amount: Rs.", amount)
                    print("Updated Balance: Rs.", balance)
                else:
                    print("Invalid amount!")

            except ValueError:
                print("Please enter a valid number!")

        # Withdraw Money
        elif choice == "3":
            try:
                amount = float(input("Enter withdrawal amount: "))

                if amount <= 0:
                    print("Invalid amount!")

                elif amount <= balance:
                    balance -= amount
                    print("\nWithdrawal Successful!")
                    print("Withdrawn Amount: Rs.", amount)
                    print("Remaining Balance: Rs.", balance)

                else:
                    print("Insufficient Balance!")

            except ValueError:
                print("Please enter a valid number!")

        # Exit
        elif choice == "4":
            print("\nThank you for using our ATM!")
            print("Please collect your card.")
            break

        else:
            print("Invalid choice! Please try again.")

else:
    print("\nIncorrect PIN!")
    print("Access Denied!")
