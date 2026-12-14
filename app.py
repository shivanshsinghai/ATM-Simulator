bal = 0
og_pin = None


def set_pin():
    global og_pin

    if og_pin is not None:
        old_pin = input("Enter your current 4 Digit PIN: ")
        if old_pin != og_pin:
            print("Invalid PIN")
            return

    pin = input("Enter a 4 Digit Pin: ")
    confirm_pin = input("Confirm your Pin: ")

    if len(pin) == 4 and pin.isdigit():
        if pin == confirm_pin:
            og_pin = pin
            print("Pin set successful")
        else:
            print("PIN does not match")
    else:
        print("Invalid PIN! PIN must contain exactly 4 digits.")


def check_bal():
    if og_pin is None:
        print("Please set your PIN first")
        return

    pin = input("Enter a 4 Digit Pin: ")
    if pin == og_pin:
        print("Your current balance is:", bal)
    else:
        print("Invalid PIN")


def deposit():
    global bal

    if og_pin is None:
        print("Please set your PIN first")
        return

    pin = input("Enter a 4 Digit Pin: ")
    if pin == og_pin:
        try:
            amount = float(input("Enter deposit amount: "))
            if amount > 0:
                bal += amount
                print("Amount deposited successfully")
                print("Updated balance:", bal)
            else:
                print("Enter a valid deposit amount")
        except ValueError:
            print("Invalid amount! Please enter numbers only.")
    else:
        print("Invalid PIN")


def withdraw():
    global bal

    if og_pin is None:
        print("Please set your PIN first")
        return

    pin = input("Enter a 4 Digit Pin: ")
    if pin == og_pin:
        try:
            amount = float(input("Enter withdrawal amount: "))
            if amount <= 0:
                print("Enter a valid withdrawal amount")
            elif amount <= bal:
                bal -= amount
                print("Withdrawal successful")
                print("Remaining balance:", bal)
            else:
                print("Insufficient balance")
        except ValueError:
            print("Invalid amount! Please enter numbers only.")
    else:
        print("Invalid PIN")


def services():
    while True:
        print("\n------WELCOME TO THIS ATM------")
        print("Enter 1: Deposit")
        print("Enter 2: Withdraw")
        print("Enter 3: Check Balance")
        print("Enter 4: Set Pin")
        print("Enter 5: Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            deposit()
        elif choice == '2':
            withdraw()
        elif choice == '3':
            check_bal()
        elif choice == '4':
            set_pin()
        elif choice == '5':
            print("Thank you for using ATM")
            break
        else:
            print("Invalid choice! Please select 1-5")

        cont = input("\nDo you want to continue (y/n)? : ")
        if cont.lower() != 'y':
            print("Thank you for using ATM")
            break


services()