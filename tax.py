def calculate_withholding_tax(annual_taxable_income):
    if annual_taxable_income <= 250000:
        return 0
    elif annual_taxable_income <= 400000:
        return (annual_taxable_income - 250000) * 0.15
    elif annual_taxable_income <= 800000:
        return 22500 + (annual_taxable_income - 400000) * 0.20
    elif annual_taxable_income <= 2000000:
        return 102500 + (annual_taxable_income - 800000) * 0.25
    elif annual_taxable_income <= 8000000:
        return 402500 + (annual_taxable_income - 2000000) * 0.30
    else:
        return 2202500 + (annual_taxable_income - 8000000) * 0.35

def calculate_pagibig(monthly_gross_pay):
    if monthly_gross_pay <= 1500:
        return monthly_gross_pay * 0.01
    elif monthly_gross_pay <= 4999.99:
        return monthly_gross_pay * 0.02
    else:
        return monthly_gross_pay * 0.03

def calculate_philhealth(monthly_gross_pay):
    if monthly_gross_pay <= 10000:
        return 200
    elif monthly_gross_pay < 80000:
        employee_share = monthly_gross_pay * 0.02
        if employee_share > 1600:
            return 1600
        else:
            return employee_share
    else:
        return 1600

def validate_positive_input(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            else:
                print("Error: Value must be positive.")
        except ValueError:
            print("Error: Invalid input. Please enter a number.")

while True:
    name = input("Name of employee: ").strip()
    
    days_worked = validate_positive_input("No. of days worked: ")
    base_rate = validate_positive_input("Base Rate (per day): ")
    
    monthly_gross_pay = days_worked * base_rate
    annual_taxable_income = monthly_gross_pay * 12
    
    withholding_tax = calculate_withholding_tax(annual_taxable_income) / 12
    pagibig_contribution = calculate_pagibig(monthly_gross_pay)
    philhealth_contribution = calculate_philhealth(monthly_gross_pay)
    
    net_pay = monthly_gross_pay - withholding_tax - pagibig_contribution - philhealth_contribution
    
    print(f"\nEMPLOYEE: {name.upper()}")
    print(f"Gross Pay: ₱{monthly_gross_pay:,.2f}")
    print(f"Withholding Tax: ₱{withholding_tax:,.2f}")
    print(f"Pag-Ibig Contribution: ₱{pagibig_contribution:,.2f}")
    print(f"Philhealth Contribution: ₱{philhealth_contribution:,.2f}")
    print(f"Net Pay: ₱{net_pay:,.2f}")
    
    continue_prompt = input("\nCompute another employee <y/n>? ").strip().lower()
    
    if continue_prompt == 'y':
        print()
    else:
        break