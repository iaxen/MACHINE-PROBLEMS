monthly_gross = float(input("INPUT MONTHLY GROSS SALARY (PHP):" ))

annual_salary = monthly_gross * 12
print(f"ANNUAL SALARY (PHP): {annual_salary:.2f}")

#tax rate
if annual_salary  <= 250000:
    tax_rate = 0
elif annual_salary  <= 400000:
    tax_rate = 0.15
elif annual_salary  <= 800000:
    tax_rate = 0.20
elif annual_salary  <= 2000000:
    tax_rate = 0.25
elif annual_salary  <= 8000000:
    tax_rate = 0.30
else:
    tax_rate = 0.35

print(f"INCOME TAX IS {int(tax_rate * 100)}%")

monthly_income_tax = (annual_salary * tax_rate) / 12

#SSS
if monthly_gross  < 4000:
    sss = 180
elif monthly_gross  <= 6999:
    sss = 200
elif monthly_gross  <= 9999:
    sss = 300
elif monthly_gross  <= 11999:
    sss = 400
elif monthly_gross  <= 13999:
    sss = 500
elif monthly_gross  <= 15999:
    sss = 600
elif monthly_gross  <= 17999:
    sss = 700
elif monthly_gross <= 19999:
    sss = 800
else:
    sss = 900

#PhilHealth
if monthly_gross <= 90000:
    PhilHealth = 225
else:
    PhilHealth = 2025

#Pag-Ibig
if monthly_gross <= 1500:
    PagIbig = monthly_gross * 0.01
elif monthly_gross <= 5000:
    PagIbig = monthly_gross * 0.02
else:
    PagIbig = 100

total_deductions = monthly_income_tax + sss + PhilHealth + PagIbig
net_salary = monthly_gross - total_deductions

#OUTPUT
print("\nLESS DEDUCTIONS:")
print(f"MONTHLY INCOME TAX (PHP): {monthly_income_tax:.0f}")
print(f"SSS (PHP): {sss:.0f}")
print(f"PHILHEALTH (PHP): {PhilHealth:.0f}")
print(f"PAG-IBIG (PHP): {PagIbig:.0f}")

print(f"\nTOTAL DEDUCTION (PHP): {total_deductions:.0f}")
print(f"\nNET SALARY (PHP): {net_salary:.0f}")