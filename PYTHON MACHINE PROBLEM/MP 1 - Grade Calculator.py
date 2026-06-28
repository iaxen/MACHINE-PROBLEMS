def calculate_cumulative(prelim, midterm, prefinal, final):
    new_mt = 0.3 * prelim + 0.7 * midterm
    new_pf = 0.3 * new_mt + 0.7 * prefinal
    new_f = 0.3 * new_pf + 0.7 * final
    return round(new_mt, 2), round(new_pf, 2), round(new_f, 2)

prelim = float(input("Enter Prelim grade: "))
midterm = float(input("Enter Midterm grade: "))
prefinal = float(input("Enter PreFinal grade: "))
final = float(input("Enter Final grade: "))

new_mt, new_pf, new_f = calculate_cumulative(prelim, midterm, prefinal, final)

print(f"\nCalculated Grades:")
print(f"New Midterm: {new_mt}")
print(f"New PreFinal: {new_pf}")
print(f"Final Grade (New F): {new_f}")
