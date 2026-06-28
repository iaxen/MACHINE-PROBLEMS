Prices = {
    1:50, #SPAGHETTI
    2:45, #HAMBURGER
    3:75, #FRIEDCHICKEN
    4:60, #BURGER STREAK
    5:30, #FRIES
    6:20, #PIE
    7:25, #ICE CREAM
    8:65, #COMBO MEAL 1 (SPAGETTI + PIE)
    9:70, #COMBO MEAL 2 (HAMBURGER + FRIES)
    10:90, #COMBO MEAL 3 (BURGER STEAK + ICE CREAM)
}

for attempt in range (1, 4):
    print("\n**********************FOOD ORDERING SYSTEM*********************")
    print("\nMENU AND PRICES")
    print("\n[1] SPAGHETTI - PHP 50.00")
    print("[2] HAMBURGER - PHP 45.00")
    print("[3] FRIED CHICKEN - PHP 75.00")
    print("[4] BURGER STEAK - PHP 60.00")
    print("[5] FRIES - PHP 30.00")
    print("[6] PIE - PHP 20.00")
    print("[7] ICE CREAM - PHP 25.00")
    print("[8] COMBO MEAL 1 (SPAGETTI AND PIE) - PHP 65.00")
    print("[9] COMBO MEAL 2 (HAMBURGER AND FRIES) - PHP 70.00")
    print("[10] COMBO MEAL 3 (BURGER STEAK AND ICE CREAM) - PHP 90.00")
    print("[11] EXIT")

    choice = int(input("\nPLEASE ENTER YOUR CHOICE [1-11] : "))
    if not 1 <= choice <= 11:
        print("INVALID CHOICE. PLEASE SELECT BETWEEN 1 AND 11.")

    match choice:
        case 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10:
            qty = int(input("PLEASE ENTER TOTAL QUANTITY : "))
            total = Prices[choice] * qty
            print(f"TOTAL AMOUNT DUE : {total:.2f}")

            cash = float(input("ENTER CASH AMOUNT :"))
            change = cash - total

            if change >= 0:
                print(f"CHANGE: {change:.2f}")
                print("THANK YOU FOR YOUR ORDER.")
            else:
                print("INSUFICIENT CASH, TRANSACTION CANCELLED")

        case 11:
            print("\nEXITING THE SYSTEM. SEE YOU ON YOUR NEXT VISIT.")
            break

else:
    print("MAXIMUM ATTEMPT REACHED, PROGRAM TERMINATED")


