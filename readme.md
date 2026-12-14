

🏧 ATM Simulator Using Python
Python
Interface
Dependencies

📌 Project Overview
A terminal-based ATM Simulator developed using Python that replicates basic ATM operations, including PIN management, deposits, withdrawals, and balance enquiries. The project demonstrates fundamental Python programming concepts through a practical banking simulation.

✨ Features
Create and confirm a four-digit PIN.
Change an existing PIN after verifying the current PIN.
Authenticate users before accessing banking operations.
Deposit and withdraw money.
Check the available account balance.
Validate transaction amounts and prevent overdrafts for ordinary finite amounts.
Handle invalid numeric inputs using exception handling.
Perform multiple transactions through a menu-driven interface.
🛠️ Technologies and Concepts Used
Python 3
Functions and global variables
Conditional statements (if, elif, else)
Loops (while)
Exception handling (try, except)
String methods and input validation
Command-line interface (CLI)
📂 Project Structure
ATM-Simulator/
├── atm.py       # Main Python program
└── README.md    # Project documentation
🚀 Installation and Setup
1. Prerequisites
Install Python 3 from python.org. Install Git if you want to clone the repository.

Verify your Python installation:

python --version
2. Clone the repository
git clone https://github.com/shivanshsinghai/ATM-Simulator.git
cd ATM-Simulator
Alternatively, download the repository as a ZIP file from GitHub and extract it.

3. Run the application
python atm.py
If your system uses python3, run python3 atm.py instead. On Windows, py atm.py is another option.

No external Python libraries or pip install commands are required.

The commands assume the repository is named ATM-Simulator and the script is named atm.py. Adjust them if your actual names differ.

📖 User Guide
When the application starts, the following menu appears:

------WELCOME TO THIS ATM------
Enter 1: Deposit
Enter 2: Withdraw
Enter 3: Check Balance
Enter 4: Set Pin
Enter 5: Exit
Option	Operation	Instructions
1	Deposit	Enter your PIN and a positive deposit amount.
2	Withdraw	Enter your PIN and an amount within your available balance.
3	Check Balance	Enter your PIN to view the current balance.
4	Set / Change PIN	Enter and confirm a four-digit PIN. If changing it, verify your current PIN first.
5	Exit	Close the application.
Getting Started
Select option 4 to create your PIN before performing any transactions.
Enter a four-digit PIN and confirm it.
Enter y when asked whether you want to continue.
Select option 1 to deposit money into your account.
Use options 2 and 3 to withdraw money or check your balance.
Select option 5, or enter n at the continuation prompt, to exit.
💻 Sample Execution
Enter your choice: 4
Enter a 4 Digit Pin: 1234
Confirm your Pin: 1234
Pin set successful

Do you want to continue (y/n)? : y
After the menu appears again:

Enter your choice: 1
Enter a 4 Digit Pin: 1234
Enter deposit amount: 5000
Amount deposited successfully
Updated balance: 5000.0

Do you want to continue (y/n)? : y
After selecting withdrawal from the menu:

Enter your choice: 2
Enter a 4 Digit Pin: 1234
Enter withdrawal amount: 1500
Withdrawal successful
Remaining balance: 3500.0
⚙️ Function Overview
Function	Description
set_pin()	Creates or updates the account PIN.
deposit()	Validates the PIN and adds money to the balance.
withdraw()	Validates the PIN and checks available funds before withdrawal.
check_bal()	Displays the current balance after PIN verification.
services()	Displays the ATM menu and manages the application loop.
⚠️ Current Limitations
The balance and PIN are stored in memory and reset when the program closes.
The application supports only one simulated account.
PIN input is visible and stored as plain text in memory.
Floating-point arithmetic is used for money, and non-finite inputs such as inf are not explicitly rejected.
This is an educational simulation, not a production banking application.
🔮 Future Enhancements
Store account details using a database or file handling.
Support multiple user accounts.
Add transaction history and mini statements.
Hide PIN input and implement secure PIN hashing.
Limit incorrect PIN attempts.
Use Decimal and reject non-finite transaction amounts.
Refactor the application using object-oriented programming.
Develop a graphical user interface.
👨‍💻 Author
Shivansh Singh

GitHub: @shivanshsinghai

🤝 Contributions
Suggestions, bug reports, and improvements are welcome. Feel free to fork the repository and submit a pull request.

⭐ If you find this project useful, consider giving the repository a star!




