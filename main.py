employees = {}

def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    age = input("Enter Age: ")
    department = input("Enter Department: ")
    salary = input("Enter Salary: ")

    employees[emp_id] = {
        "name": name,
        "age": age,
        "department": department,
        "salary": salary
    }

    print("Employee Added Successfully!")


def view_employees():
    if not employees:
        print("No Employees Found!")
    else:
        for emp_id, details in employees.items():
            print("\nEmployee ID:", emp_id)
            print("Name:", details["name"])
            print("Age:", details["age"])
            print("Department:", details["department"])
            print("Salary:", details["salary"])


def search_employee():
    emp_id = input("Enter Employee ID to Search: ")

    if emp_id in employees:
        print("Employee Found!")
        print(employees[emp_id])
    else:
        print("Employee Not Found!")


def update_employee():
    emp_id = input("Enter Employee ID to Update: ")

    if emp_id in employees:
        employees[emp_id]["name"] = input("Enter New Name: ")
        employees[emp_id]["age"] = input("Enter New Age: ")
        employees[emp_id]["department"] = input("Enter New Department: ")
        employees[emp_id]["salary"] = input("Enter New Salary: ")

        print("Employee Updated Successfully!")
    else:
        print("Employee Not Found!")


def delete_employee():
    emp_id = input("Enter Employee ID to Delete: ")

    if emp_id in employees:
        del employees[emp_id]
        print("Employee Deleted Successfully!")
    else:
        print("Employee Not Found!")


def main():
    while True:
        print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            update_employee()
        elif choice == "5":
            delete_employee()
        elif choice == "6":
            print("Thank You!")
            break
        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()
