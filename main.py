
def calculate_bonus(base_salary, performance_rating):
    if performance_rating == 5:
        bonus = 0.20
    elif performance_rating == 3 or performance_rating ==4 :
        bonus = 0.10
    else:
        bonus = 0.0
    return base_salary * bonus


def calculate_tax(gross_salary):
    if gross_salary > 7000:
        tax = 0.15
    elif gross_salary >= 3000 and gross_salary <= 7000:
        tax = 0.10
    else:
        tax = 0.0
    return gross_salary * tax


def main_hr_app():
    # read from user
    employee_name = input("Enter Employee Name : ")
    employee_department = input("Enter Employee Depatrment : ")
    base_salary = float(input("Enter Base Salry : "))
    
    if base_salary < 0:
        print("Salary must be not negative :/")
        return 

    performance_rating = int(input("Enter Performance Rating : "))
    
    if performance_rating < 1 or performance_rating > 5:
        print("Performance Rating must be 1-5")
        return 
    
    # calculate
    bonus_amount = calculate_bonus(base_salary,performance_rating)
    gross_salary = base_salary + bonus_amount
    tax_amount = calculate_tax(gross_salary)
    net_salary = gross_salary - tax_amount

    # output
    print("-"*30)
    print(f"""Employee Name : {employee_name} 
    Employee Department : {employee_department} 
    Base Salary : {base_salary} 
    Bonus Amount : {bonus_amount} 
    Gross Salary : {gross_salary} 
    Tax Amount : {tax_amount} 
    Net Salary : {net_salary}""")
    print("-"*30)
    return


main_hr_app()

