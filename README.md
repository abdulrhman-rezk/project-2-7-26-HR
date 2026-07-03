# Corporate Talent & Payroll Management System

## Description

This project is a simple HR and Payroll Management System built using Python.

The application calculates:

- Employee bonus
- Gross salary
- Tax deduction
- Net salary

It also validates user input before processing payroll data.

---

## Features

### Function 1

```python
calculate_bonus(base_salary, performance_rating)
```

**Bonus Rules**

- Rating = 5 → 20% Bonus
- Rating = 3 or 4 → 10% Bonus
- Rating < 3 → No Bonus

**Returns**

- Bonus Amount (float)

---

### Function 2

```python
calculate_tax(gross_salary)
```

**Tax Rules**

- Gross Salary > 7000 → 15% Tax
- Gross Salary between 3000 and 7000 → 10% Tax
- Gross Salary < 3000 → No Tax

**Returns**

- Tax Amount (float)

---

### Function 3

```python
main_hr_app()
```

**Reads**

- Employee Name
- Department
- Base Salary
- Performance Rating

**Input Validation**

- Base Salary must be greater than or equal to 0.
- Performance Rating must be between 1 and 5.

If the input is invalid, an error message is displayed and the program terminates.

**Calculates**

- Bonus
- Gross Salary
- Tax
- Net Salary

**Displays**

- Employee Name
- Department
- Base Salary
- Bonus
- Gross Salary
- Tax
- Net Salary

---

## How to Run

1. Clone the repository.

```bash
git clone <repository-url>
```

2. Open the project folder.

3. Run:

```bash
python main.py
```

4. Enter the required employee information.

---

## Example

```text
Enter Employee Name: Abdo
Enter Department: HR
Enter Base Salary: 5000
Enter Performance Rating: 5

----------------------------------------
Employee Name : Abdo
Department : HR
Base Salary : 5000.00 EGP
Bonus : 1000.00 EGP
Gross Salary : 6000.00 EGP
Tax : 600.00 EGP
Net Salary : 5400.00 EGP
----------------------------------------
```

---

## Technologies Used

- Python 3
- Functions
- Conditional Statements
- User Input
- Input Validation
- Formatted Output

---

## Author

**Abdulrahman Rezk**