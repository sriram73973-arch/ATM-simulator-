from .modules1 import ATMAccount


def run_app():
    """Run interactive ATM application."""
    print("\n--- WELCOME TO THE INTERACTIVE ATM ---")

    # Step 1: Initialize a test account
    print("\nCreating a sample account for testing...")
    card = input("Set a Card Number (e.g., 1234): ")
    pin = input("Set a 4-digit PIN (e.g., 1111): ")
    try:
        initial_balance = float(
            input("Enter initial deposit balance (e.g., 100): ")
        )
    except ValueError:
        print("Invalid amount. Starting with $0.00")
        initial_balance = 0.0

    account = ATMAccount(card_number=card, pin=pin, balance=initial_balance)
    print(f"\nAccount created successfully for card {card}!")

    # Step 2: Interactive Menu Loop
    while True:
        print("\n" + "=" * 30)
        print("ATM MENU")
        print("=" * 30)
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. View Transaction History")
        print("5. Exit")
        print("=" * 30)

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            account.check_balance()

        elif choice == "2":
            try:
                amount = float(input("Enter deposit amount: $"))
                note = input("Enter a description (or press Enter to skip): ")
                if note.strip():
                    account.deposit(amount, description=note)
                else:
                    account.deposit(amount)
            except ValueError:
                print("Error: Please enter a valid numerical amount.")

        elif choice == "3":
            try:
                amount = float(input("Enter withdrawal amount: $"))
                note = input("Enter a description (or press Enter to skip): ")
                if note.strip():
                    account.withdraw(amount, description=note)
                else:
                    account.withdraw(amount)
            except ValueError:
                print("Error: Please enter a valid numerical amount.")

        elif choice == "4":
            account.display_transaction_history()

        elif choice == "5":
            print("\nThank you for using the ATM. Goodbye!")
            break

        else:
            print("Invalid selection. Please choose an option between 1 and 5.")