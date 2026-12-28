employees = [
    {"name": "Anjali", "basic_salary": 25000, "bonus": 3000},
    {"name": "Ravi", "basic_salary": 30000, "bonus": 5000},
    {"name": "Priya", "basic_salary": 28000, "bonus": 2000},
    {"name": "Arjun", "basic_salary": 22000, "bonus": 1500},
    {"name": "Sneha", "basic_salary": 35000, "bonus": 4000}
]

# Calculate total salary for each employee
payroll = list(map(
    lambda employee: {
        "name": employee["name"],
        "total_salary": employee["basic_salary"] + employee["bonus"]
    },
    employees
))

# Find employees earning more than ₹30,000
high_earners = list(filter(
    lambda employee: employee["total_salary"] > 30000,
    payroll
))

# Calculate total payroll expense
total_payroll = sum(
    employee["total_salary"] for employee in payroll
)

print("Employee Payroll Report")
print("-" * 30)

for employee in payroll:
    print(f'{employee["name"]}: ₹{employee["total_salary"]}')

print("\nEmployees Earning Above ₹30,000:")
for employee in high_earners:
    print(f'{employee["name"]}: ₹{employee["total_salary"]}')

print(f"\nTotal Payroll Expense: ₹{total_payroll}")