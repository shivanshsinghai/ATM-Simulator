
# 🏧 ATM Simulator Using Python

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Platform](https://img.shields.io/badge/Platform-CLI-orange)
![Level](https://img.shields.io/badge/Level-Beginner-yellow)

## 📌 Project Overview

The ATM Simulator is a terminal-based banking application developed using Python. It simulates basic ATM operations such as setting and changing a PIN, depositing money, withdrawing money, and checking account balances.

The project demonstrates the practical implementation of Python fundamentals, functions, conditional statements, loops, global variables, input validation, and exception handling.

---

## ✨ Features

- 🔐 Four-digit PIN authentication
- 🔑 Set and change ATM PIN
- 💰 Deposit money
- 💸 Withdraw money
- 💳 Check account balance
- 🛡️ PIN verification before transactions
- ⚠️ Insufficient balance validation
- ✅ Input validation and exception handling
- 🔄 Interactive menu-driven interface
- 🚪 Exit functionality

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.x | Programming language |
| VS Code | Development environment (recommended) |
| Git | Version control |
| GitHub | Project hosting |
| CLI | User interaction |

---

## 🧠 Python Concepts Implemented

- Variables and data types
- Global variables
- Functions
- Conditional statements (if, elif, else)
- While loops
- Exception handling (try, except)
- String methods
- Type conversion
- Input validation
- Break and return statements

---

## 📂 Project Structure

```text
ATM-Simulator/
│
├── atm.py
└── README.md
```

---

## 🚀 Installation and Setup

### Step 1: Install Python

Download and install Python 3 from the official website:

https://www.python.org/downloads/

Verify the installation by running:

```bash
python --version
```

### Step 2: Clone the Repository

Open your terminal or command prompt and execute:

```bash
git clone https://github.com/shivanshsinghai/ATM-Simulator.git
```

### Step 3: Navigate to the Project Directory

```bash
cd ATM-Simulator
```

### Step 4: Run the Application

```bash
python atm.py
```

If your system uses the `python3` command, run:

```bash
python3 atm.py
```

> No external Python libraries or dependencies are required.

---

## 📖 User Guide

After running the application, the following menu will appear:

```text
------WELCOME TO THIS ATM------

Enter 1: Deposit
Enter 2: Withdraw
Enter 3: Check Balance
Enter 4: Set Pin
Enter 5: Exit

Enter your choice:
```

### 1️⃣ Set Your PIN

Before performing any transaction, you must set a four-digit PIN.

- Select option `4`.
- Enter a four-digit numeric PIN.
- Confirm your PIN.
- A success message will appear if both PINs match.

```text
Enter your choice: 4
Enter a 4 Digit Pin: 1234
Confirm your Pin: 1234
Pin set successful
```

To change an existing PIN, you must first enter your current PIN.

### 2️⃣ Deposit Money

- Select option `1`.
- Enter your correct PIN.
- Enter the amount you want to deposit.
- Your account balance will be updated.

```text
Enter your choice: 1
Enter a 4 Digit Pin: 1234
Enter deposit amount: 5000
Amount deposited successfully
Updated balance: 5000.0
```

### 3️⃣ Withdraw Money

- Select option `2`.
- Enter your correct PIN.
- Enter the withdrawal amount.
- The system checks whether sufficient balance is available.

```text
Enter your choice: 2
Enter a 4 Digit Pin: 1234
Enter withdrawal amount: 2000
Withdrawal successful
Remaining balance: 3000.0
```

### 4️⃣ Check Account Balance

- Select option `3`.
- Enter your correct PIN.
- Your current account balance will be displayed.

```text
Enter your choice: 3
Enter a 4 Digit Pin: 1234
Your current balance is: 3000.0
```

### 5️⃣ Continue or Exit

After each operation, the application asks:

```text
Do you want to continue (y/n)? :
```

- Enter `y` to return to the main menu.
- Enter `n` to exit the application.
- Alternatively, select option `5` from the main menu.

```text
Thank you for using ATM
```

---

## ⚙️ Function Description

| Function | Description |
|----------|-------------|
| `set_pin()` | Creates or updates the four-digit ATM PIN. |
| `check_bal()` | Displays the current account balance after PIN verification. |
| `deposit()` | Deposits money and updates the account balance. |
| `withdraw()` | Withdraws money after validating the available balance. |
| `services()` | Displays the main menu and manages application execution. |

### Global Variables

| Variable | Initial Value | Purpose |
|----------|---------------|---------|
| `bal` | `0` | Stores the current account balance. |
| `og_pin` | `None` | Stores the user's ATM PIN. |

---

## 🔄 Application Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Display ATM Menu]
    B --> C{Select Option}

    C -->|1| D[Deposit Money]
    C -->|2| E[Withdraw Money]
    C -->|3| F[Check Balance]
    C -->|4| G[Set or Change PIN]
    C -->|5| H([Exit])
    C -->|Invalid| K[Display Error]

    D --> I{Continue?}
    E --> I
    F --> I
    G --> I
    K --> I

    I -->|Yes| B
    I -->|No| H
```

---

## 🛡️ Error Handling and Validation

The application handles the following scenarios:

| Scenario | System Response |
|----------|-----------------|
| PIN not configured | Requests the user to set a PIN first |
| Incorrect PIN | Displays an invalid PIN message |
| PIN length is incorrect | Rejects the PIN |
| PIN confirmation mismatch | Displays a PIN mismatch message |
| Negative or zero deposit | Rejects the deposit |
| Negative or zero withdrawal | Rejects the withdrawal |
| Insufficient balance | Rejects the withdrawal |
| Non-numeric transaction amount | Handles ValueError |
| Invalid menu selection | Displays an invalid choice message |

---

## ⚠️ Current Limitations

- Supports only a single user account.
- Account balance and PIN are stored temporarily in memory.
- All data resets when the application closes.
- PIN input is visible in the terminal.
- PIN is stored without hashing or encryption.
- Transaction history is not maintained.
- Floating-point arithmetic is used for monetary calculations.
- Non-finite amounts such as infinity are not explicitly rejected.

This project is intended for educational purposes and is not suitable for real-world banking operations.

---

## 🔮 Future Enhancements

- [ ] Object-Oriented Programming implementation
- [ ] Multiple user accounts
- [ ] Permanent data storage using file handling
- [ ] Database integration using SQLite or MySQL
- [ ] Secure PIN hashing
- [ ] Hidden PIN input using getpass
- [ ] Transaction history
- [ ] Daily withdrawal limit
- [ ] Account locking after multiple incorrect PIN attempts
- [ ] Decimal-based monetary calculations
- [ ] Improved transaction amount validation
- [ ] Graphical User Interface using Tkinter
- [ ] Web-based ATM application

---

## 🎯 Learning Outcomes

By developing this project, I gained practical experience in:

- Implementing real-world problems using Python.
- Building menu-driven applications.
- Managing application state using global variables.
- Implementing basic authentication.
- Handling user input and runtime exceptions.
- Writing reusable and structured functions.
- Developing logical problem-solving skills.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome!

1. Fork this repository.
2. Create a new feature branch.

```bash
git checkout -b feature/improvement
```

3. Commit your changes.

```bash
git commit -m "Add new improvement"
```

4. Push your changes.

```bash
git push origin feature/improvement
```

5. Open a Pull Request.

---

## 👨‍💻 Author

### Shivansh Singh

Aspiring AI/ML Engineer | Python Developer | Data Science Enthusiast

[![GitHub](https://img.shields.io/badge/GitHub-shivanshsinghai-181717?style=for-the-badge&logo=github)](https://github.com/shivanshsinghai)

---

## ⭐ Support

If you found this project useful, consider giving this repository a star.

---

<div align="center">

**Developed with ❤️ and Python by Shivansh Singh**

</div>
