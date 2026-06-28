account = {
    "account_no": "",
    "account_name": "",
    "balance": 0.0
}

def create_account():
    print("\nCREATE ACCOUNT")
    account["account_no"] = input("Account No.: ")
    account["account_name"] = input("Account Name: ")
    account["balance"] = float(input("Available Balance: "))
    print("\nAccount successfully created!\n")

def display_account():
    print("\nDISPLAY ACCOUNT")
    print(f"Account No.: {account['account_no']}")
    print(f"Account Name: {account['account_name']}")
    print(f"Available Balance: {account['balance']:.2f}\n")

def account_deposit():
    print("\nACCOUNT DEPOSIT")
    amount = float(input("Amount: "))
    account["balance"] += amount
    print(f"Available Balance: {account['balance']:.2f}\n")

def send_transfer():
    print("\nSEND/TRANSFER")
    receiver = input("Receiver's Account Number: ")
    amount = float(input("Amount: "))
    if amount <= account["balance"]:
        account["balance"] -= amount
        print(f"Successfully sent {amount:.2f} to Account {receiver}.")
    else:
        print("Insufficient balance.")
    print(f"Available Balance: {account['balance']:.2f}\n")

def pay_bills():
    print("\nPAY BILLS")
    biller = input("Biller Account Number: ")
    amount = float(input("Amount: "))
    if amount <= account["balance"]:
        account["balance"] -= amount
        print(f"Successfully paid {amount:.2f} to Biller {biller}.")
    else:
        print("Insufficient balance.")
    print(f"Available Balance: {account['balance']:.2f}\n")

def exit_program():
    print("\nExiting the program. Thank you!\n")
    exit()

def main():
    create_account()
    while True:
        print("MENU")
        print("1. DISPLAY ACCOUNT")
        print("2. ACCOUNT DEPOSIT")
        print("3. SEND/TRANSFER")
        print("4. PAY BILLS")
        print("5. EXIT")
        choice = input("Please enter your choice [1-5]: ")

        if choice == "1":
            display_account()
        elif choice == "2":
            account_deposit()
        elif choice == "3":
            send_transfer()
        elif choice == "4":
            pay_bills()
        elif choice == "5":
            exit_program()
        else:
            print("Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()
