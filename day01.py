employee_name=[]
employee_age=[]
monthly_salary=[]
for i in range(10):
    name=input("Enter name: ")
    employee_name.append(name)
    age=int(input("Enter age: "))
    employee_age.append(age)
    salary=int(input("Enter Salary"))
    monthly_salary.append(salary)
employees=[{
        "name": employee_name[i],
        "age": employee_age[i],
        "salary": monthly_salary[i]
     }
     for i in range(10)
    ]    
total_salary_expenditure=sum(monthly_salary)
average_salary=total_salary_expenditure/10
highest_salary=max(monthly_salary)
lowest_salary=min(monthly_salary)
print("Total salary expenditure: ",total_salary_expenditure)
print("Average salary: ",average_salary)
print("Highest salary: ",highest_salary)
print("Lowest salary: ",lowest_salary)
employees.sort(key=lambda x: x["salary"])
for employee in employees:
    if employee["salary"]>=30000:
        print(employee["name"], "High Salary") 
    elif employee["salary"]>=20000:
        print(employee["name"], "Medium Salary")
    else:
        print(employee["name"], "Entry Level")
search_name=input("Enter employee name: ")
for employee in employees:
    if employee["name"].lower()==search_name.lower():
         print("Employee found:", employee)
         break        




