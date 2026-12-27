name  = input("Enter your name: ")
pin = input("Enter your PIN: ")
balance = int(input("Enter your balance: "))


if input("Enter pin:") == pin:
    while True:
        print("1. check balance")
        print("2. withdraw money")
        print("3. deposit money")
        print("4. change pin")
        print("5. exit")

        choice = input("choose an option: ")
        if choice == "1":
            print("your balance is: ", balance)
        elif choice == "2":
            amount = int(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance -= amount
                print("Withdrawal successful. New balance is: ", balance)
            else:
                print("Insufficient funds.")
        elif choice == "3":
            amount = int(input("Enter amount to deposit: "))
            balance += amount
            print("Deposit successful. New balance is: ", balance)
        elif choice == "4":
            new_pin = input("Enter new PIN: ")
            pin = new_pin
            print("PIN changed successfully.")
        elif choice == "5":
            print("Thank you for using the ATM.")
            break
        else:
            print("Invalid option. Please try again.")
else:
    print("Incorrect PIN. Access denied.")