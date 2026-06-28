records = [] # Initialize an empty list to store all active student records
deleted_numbers = [] # List to temporarily store deleted record numbers
next_record_number = 1  # Keeps track of the next record number to assign for new records


def add_new_record():
    global next_record_number  # allow function to modify the global counter
    print("\n*************** ADD NEW RECORD ***************")

    # Ask how many records to create
    num = int(input("INPUT NUMBER OF RECORD(S) TO BE CREATED : "))

    # Loop to create the specified number of records
    for i in range(num):

        # If there are deleted record numbers, reuse the lowest one
        if deleted_numbers:
            record_no = deleted_numbers.pop(0)
        else:
            # assign the next available record number
            record_no = next_record_number
            next_record_number += 1  # to avoid having same record number

        print(f"\n--- RECORD {record_no} ---")

        # Create a new dictionary to store student information
        record = {
            "number_of_record": record_no,
            "student_number": input("INPUT STUDENT NUMBER : "),
            "student_name": input("INPUT NAME : "),
            "student_course": input("INPUT COURSE : "),
            "student_year": input("INPUT YEAR : "),
            "student_section": input("INPUT SECTION : "),
            "student_GWA": float(input("INPUT GWA : "))
        }  # NEW RECORD DICTIONARY

        # Add the dictionary to the records list
        records.append(record)
        print("NEW RECORD SUCCESSFULLY ADDED!")

    print(f"\nTOTAL {num} RECORD(S) SUCCESSFULLY ADDED!\n")


def display_all_record():
    print("\n*********** DISPLAY ALL RECORDS **********")

    # Check if there are no records to show
    if not records:
        print("NO RECORDS FOUND.\n")
        return

    # Sort the records list by record number to display them in order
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

    # Check if record is empty
    if not records:
        print("NO RECORDS FOUND!\n")
        return

    try:
        # Ask which record number to view
        record_no = int(input("SELECT THE RECORD NUMBER YOU WANT TO DISPLAY : "))

        # Search for the record by record number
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
            # Execute if record not found in loop
            print("RECORD NUMBER DOES NOT EXIST!")

    except ValueError:
        #non-integer = errors
        print("PLEASE ENTER A VALID NUMBER.")


def edit_existing_record():
    print("\n*************** EDIT EXISTING RECORD ***************")

    # If no records exist
    if not records:
        print("NO RECORD FOUND!")
        return

    try:
        # Ask which record to edit
        record_no = int(input("\nSELECT THE RECORD NUMBER YOU WANT TO EDIT : "))

        # Search for the record number to edit
        for record in records:
            if record["number_of_record"] == record_no:
                # Display current details
                print(f"STUDENT NUMBER   : {record['student_number']}")
                print(f"NAME             : {record['student_name']}")
                print(f"COURSE           : {record['student_course']}")
                print(f"YEAR             : {record['student_year']}")
                print(f"SECTION          : {record['student_section']}")
                print(f"GWA              : {record['student_GWA']:.2f}")

                print("ENTER NEW DETAILS :")

                # Ask for updated details
                new_student_number = input("NEW STUDENT NUMBER : ")
                new_student_name = input("NEW NAME : ")
                new_student_course = input("NEW COURSE : ")
                new_student_year = input("NEW YEAR : ")
                new_student_section = input("NEW SECTION : ")
                new_student_GWA = input("NEW GWA : ")

                # Replace old datrecord with new input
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

    # Check if record list is empty
    if not records:
        print("NO RECORDS FOUND!\n")
        return

    try:
        # input which record number to delete
        record_no = int(input("ENTER THE RECORD NUMBER TO DELETE : "))

        # find record to delete
        for record in records:
            if record["number_of_record"] == record_no:
                # Remove record from list
                records.remove(record)

                # Add deleted record number to reusable list
                deleted_numbers.append(record_no)
                deleted_numbers.sort()  # keep order for reusing smallest number first
                print("RECORD HAS BEEN SUCCESSFULLY DELETED!\n")
                break
        else:
            # If the record number not exists
            print("RECORD NUMBER DOES NOT EXIST!")

    except ValueError:
        print("PLEASE ENTER A VALID NUMBER.")


def main():
    while True:
        # Display menu options
        print("\nMENU")
        print("1. ADD NEW RECORD")
        print("2. DISPLAY ALL RECORDS")
        print("3. DISPLAY EACH RECORD")
        print("4. EDIT EXISTING RECORD")
        print("5. DELETE EXISTING RECORD")
        print("6. EXIT")

        # Ask to choose an option
        choice = input("PLEASE ENTER YOUR CHOICE [1-6] : ")

        # Call functions based on user input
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
            break  # Exit the infinite loop
        else:
            print("INVALID CHOICE. PLEASE TRY AGAIN.\n")

if __name__ == "__main__":
    main()  # RUN THE PROGRAM