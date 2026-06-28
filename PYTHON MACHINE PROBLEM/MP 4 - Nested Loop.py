while True:
    try:
        rows = int(input("INPUT ROW VALUE: "))
        if rows < 1:
            print("INVALID INPUT. DO YOU WISH TO CONTINUE? [Y/N] : ", end="")
            if input().strip().lower() != "y":
                break
            else:
                continue
        break
    except ValueError:
        print("INVALD UNPUT. DO YOU WISH TO CONTINUE? Y/N : ", end="")
        if input().strip().lower() != "y":
            break

if 'rows' in locals() and rows >= 1:
    print("\nPATTERN A - RIGHT HALF PYRAMID")
    for i in range(1, rows + 1):
        print("* " * i)

if 'rows' in locals() and rows >= 1:
    print("\nPATTERN B - REVERSE RIGHT HALF PYRAMID")
    for i in range(rows, 0, -1):
        print("* " * i)

if 'rows' in locals() and rows >= 1:
    print("\nPATTERN C - LEFT HALF PYRAMID")
    for i in range(1, rows + 1):
        print("  " * (rows - i) + "* " * i)

if 'rows' in locals() and rows >= 1:
    print("\nPATTERN D - REVERSE LEFT HALF PYRAMID")
    for i in range(rows, 0, -1):
        print("  " * (rows - i) + "* " * i)