def calculate_cumulative(prelim, midterm, prefinal, final):

    new_mt = 0.3 * prelim + 0.7 * midterm
    new_pf = 0.3 * new_mt + 0.7 * prefinal
    new_f = 0.3 * new_pf + 0.7 * final
    return round(new_mt, 2), round(new_pf, 2), round(new_f, 2)

def get_system_grade(final_grade):

    if final_grade >= 96:
        return 1.00
    elif final_grade >= 93:
        return 1.25
    elif final_grade >= 90:
        return 1.50
    elif final_grade >= 87:
        return 1.75
    elif final_grade >= 84:
        return 2.00
    elif final_grade >= 81:
        return 2.25
    elif final_grade >= 78:
        return 2.50
    elif final_grade >= 75:
        return 2.75
    elif final_grade >= 72:
        return 3.00
    else:
        return 5.00  # Failing

prelim = float(input("Enter Prelim grade: "))
midterm = float(input("Enter Midterm grade: "))
prefinal = float(input("Enter PreFinal grade: "))
final = float(input("Enter Final grade: "))

new_mt, new_pf, new_f = calculate_cumulative(prelim, midterm, prefinal, final)
system_grade = get_system_grade(new_f)

print(f"\nCalculated Grades:")
print(f"New Midterm: {new_mt}")
print(f"New PreFinal: {new_pf}")
print(f"Final Grade (New F): {new_f}")
print(f"System Grade Equivalent: {system_grade}")