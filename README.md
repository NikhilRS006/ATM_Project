ATM Simulation Using Python and Git
Project Description
The ATM Simulation project is a simple, menu-driven console application developed using Python. It simulates the basic operations of an Automated Teller Machine (ATM), allowing users to perform banking activities such as checking their account balance, depositing money, and withdrawing money.
The application uses PIN authentication to provide basic access control. It also uses Git and Git Bash for source-code management and version control.
Objectives
To develop a basic ATM application using Python.
To implement PIN-based authentication.
To perform balance enquiry.
To deposit money into an account.
To withdraw money from an account.
To prevent withdrawals exceeding the available balance.
To understand Git commands and version control.
Features
PIN Authentication: Verifies the user's four-digit PIN.
Balance Enquiry: Displays the current account balance.
Deposit Money: Allows users to deposit money and updates the balance.
Withdraw Money: Allows users to withdraw money when sufficient balance is available.
Input Validation: Handles invalid amounts and incorrect menu choices.
Exit: Safely terminates the ATM application.
Technologies Used
Programming Language: Python 3
Code Editor: Visual Studio Code
Version Control: Git
Terminal: Git Bash
Platform: Windows
Initial Account Details
Details
Value
Account Balance
Rs. 5,000
ATM PIN
1234
Note: These are sample demonstration values.
📂 Project Structure
ATM_Project/
│
├── atm.py
├── README.md
└── .gitignore
🚀 How to Run the Project
Step 1: Clone the repository
git clone YOUR_GITHUB_REPOSITORY_URL
Step 2: Open the project folder
cd ATM_Project
Step 3: Run the Python program
python atm.py
Step 4: Enter the ATM PIN
Enter your 4-digit PIN: 1234
Step 5: Select an ATM operation
========== ATM MENU ==========
1. Balance Enquiry
2. Deposit Money
3. Withdraw Money
4. Exit
==============================

Sample Output
WELCOME TO ATM
Enter your 4-digit PIN: 1234
Login Successful!
1. Balance Enquiry
2. Deposit Money
3. Withdraw Money
4. Exit
Enter your choice: 2
Enter deposit amount: 100
Deposit Successful!
Deposited Amount: Rs. 100.0
Updated Balance: Rs. 5100.0
Enter your choice: 1
Current Balance: Rs. 5100.0
Enter your choice: 3
Enter withdrawal amount: 100
Withdrawal Successful!
Withdrawn Amount: Rs. 100.0
Remaining Balance: Rs. 5000.0
Enter your choice: 4
Thank you for using our ATM!
Please collect your card.
Git Commands Used
git init
git add .
git commit -m "Create ATM application"
git branch feature-deposit
git branch feature-withdrawal
git switch feature-deposit
git add .
git commit -m "Implement deposit"
git switch feature-withdrawal
git add .
git commit -m "Implement withdrawal"
git log
Learning Outcomes
Understanding Python variables and data types.
Applying conditional statements and loops.
Understanding functions and exception handling.
Implementing basic authentication logic.
Performing arithmetic operations.
Learning Git repository management.
Understanding branches, commits and merging.
Future Enhancements
Store account details using a database.
Add multiple user accounts.
Maintain transaction history.
Implement stronger authentication.
Save account balance permanently.
Conclusion
The ATM Simulation project demonstrates the basic functionalities of an ATM using Python. It provides practical knowledge of programming concepts such as conditional statements, loops, input validation and arithmetic operations. The project also helps beginners understand Git and Git Bash through repository management, branching and commits.
Developed as a Mini Project for Project Management with Git.
