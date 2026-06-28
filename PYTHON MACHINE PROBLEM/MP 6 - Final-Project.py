records = []
deleted_numbers = []
next_record_number = 1

def add_new_record():
    global next_record_number
    print("\n*************** ADD NEW RECORD ***************")
    num = int(input("INPUT NUMBER OF RECORD(S) TO BE CREATED : "))

    for i in range(num):
        if deleted_numbers:
            record_no = deleted_numbers.pop(0)
        else:
            record_no = next_record_number
            next_record_number += 1

        print(f"\n--- RECORD {record_no} ---")
        
        record = {
            "number_of_record" : record_no,
            "student_number"   : input("INPUT STUDENT NUMBER : "),
            "student_name"     : input("INPUT NAME : "),
            "student_course"   : input("INPUT COURSE : "),
            "student_year"     : input("INPUT YEAR : "),
            "student_section"  : input("INPUT SECTION : "),
            "student_GWA"      : float(input("INPUT GWA : "))
        }
        
        records.append(record)
        print("NEW RECORD SUCCESSFULLY ADDED!")

    print(f"\nTOTAL {num} RECORD(S) SUCCESSFULLY ADDED!\n")


def display_all_record():
    print("\n*********** DISPLAY ALL RECORDS **********")

    if not records:
        print("NO RECORDS FOUND.\n")
        return

    for record in sorted(records, key=lambda r: r["number_of_record"]):
        print()
        print(f"RECORD NUMBER    : {record['number_of_record']}")
        print(f"STUDENT NUMBER   : {record['student_number']}")
        print(f"NAME             : {record['student_name']}")
        print(f"COURSE           : {record['student_course']}")
        print(f"YEAR             : {record['student_year']}")
        print(f"SECTION          : {record['student_section']}")
        print(f"GWA              : {record['student_GWA']:.2f}")
        print()


def display_each_record():
    print("\n*************** DISPLAY EACH RECORD ****************")

    if not records:
        print("NO RECORDS FOUND!\n")
        return

    try:
        record_no = int(input("SELECT THE RECORD NUMBER YOU WANT TO DISPLAY : "))

        for record in records:
            if record["number_of_record"] == record_no:
                print()
                print(f"STUDENT NUMBER   : {record['student_number']}")
                print(f"NAME             : {record['student_name']}")
                print(f"COURSE           : {record['student_course']}")
                print(f"YEAR             : {record['student_year']}")
                print(f"SECTION          : {record['student_section']}")
                print(f"GWA              : {record['student_GWA']:.2f}")
                print()
                break
        else:
            print("RECORD NUMBER DOES NOT EXIST!")

    except ValueError:
        print("PLEASE ENTER A VALID NUMBER.")


def edit_existing_record():
    print("\n*************** EDIT EXISTING RECORD ***************")

    if not records:
        print("NO RECORD FOUND!")
        return

    try:
        record_no = int(input("\nSELECT THE RECORD NUMBER YOU WANT TO EDIT : "))

        for record in records:
            if record["number_of_record"] == record_no:
                print(f"STUDENT NUMBER   : {record['student_number']}")
                print(f"NAME             : {record['student_name']}")
                print(f"COURSE           : {record['student_course']}")
                print(f"YEAR             : {record['student_year']}")
                print(f"SECTION          : {record['student_section']}")
                print(f"GWA              : {record['student_GWA']:.2f}")

                print("ENTER NEW DETAILS :")

                new_student_number = input(f"NEW STUDENT NUMBER :")
                new_student_name = input(f"NEW NAME :")
                new_student_course = input(f"NEW COURSE :")
                new_student_year = input(f"NEW YEAR ")
                new_student_section = input(f"NEW SECTION :")
                new_student_GWA = input(f"NEW GWA :")
 
                record['student_number'] = new_student_number
                record['student_name'] = new_student_name
                record['student_course'] = new_student_course
                record['student_year'] = new_student_year
                record['student_section'] = new_student_section
                record['student_GWA'] = float(new_student_GWA)

                print("RECORD HAS BEEN SUCCESSFULLY EDITED!")
                break
        else:
            print("RECORD NUMBER DOES NOT EXIST!")

    except ValueError:
        print("PLEASE ENTER A VALID RECORD NUMBER.")


def delete_existing_record():
    print("\n*************** DELETE EXISTING RECORD ***************")

    if not records:
        print("NO RECORDS FOUND!\n")
        return

    try:
        record_no = int(input("ENTER THE RECORD NUMBER TO DELETE : "))

        for record in records:
            if record["number_of_record"] == record_no:
                records.remove(record)
                deleted_numbers.append(record_no)
                deleted_numbers.sort()
                print("RECORD HAS BEEN SUCCESSFULLY DELETED!\n")
                break
        else:
            print("RECORD NUMBER DOES NOT EXIST!")

    except ValueError:
        print("PLEASE ENTER A VALID NUMBER.")


def main():
    while True:
        print("\nMENU")
        print("1. ADD NEW RECORD")
        print("2. DISPLAY ALL RECORDS")
        print("3. DISPLAY EACH RECORD")
        print("4. EDIT EXISTING RECORD")
        print("5. DELETE EXISTING RECORD")
        print("6. EXIT")

        choice = input("PLEASE ENTER YOUR CHOICE [1-6] : ")

        if choice == "1":
            add_new_record()
        elif choice == "2":
            display_all_record()
        elif choice == "3":
            display_each_record()
        elif choice == "4":
            edit_existing_record()
        elif choice == "5":
            delete_existing_record()
        elif choice == "6":
            print("EXITING PROGRAM!... ")
            break
        else:
            print("INVALID CHOICE. PLEASE TRY AGAIN.\n")


if __name__ == "__main__":
    main()