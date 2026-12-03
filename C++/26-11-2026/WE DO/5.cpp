#include <iostream>
#include <iomanip>
using namespace std;

class Employee
{
protected:
    double basePay;

public:
    Employee(double pay) : basePay(pay) {}

    virtual double salary()
    {
        return basePay;
    }

    virtual ~Employee() {}
};

class OvertimeEmployee : public Employee
{
private:
    int overtimeHours;

public:
    OvertimeEmployee(double pay, int hours)
        : Employee(pay), overtimeHours(hours) {}

    double salary() override
    {
        return basePay + (overtimeHours * 200);
    }
};

int main()
{
    int choice;
    double basePay;
    cout << "1. Regular employee" << endl;
    cout << "2. Overtime employee" << endl;
    cout << "Enter choice: ";
    cin >> choice;

    if (choice == 1)
    {
        cout << "Enter base pay: ";
        cin >> basePay;
        Employee employee(basePay);
        Employee &ref = employee;
        cout << fixed << setprecision(2);
        cout << "Salary: " << ref.salary() << endl;
    }
    else if (choice == 2)
    {
        int overtimeHours;
        cout << "Enter base pay: ";
        cin >> basePay;
        cout << "Enter overtime hours: ";
        cin >> overtimeHours;
        OvertimeEmployee employee(basePay, overtimeHours);
        Employee &ref = employee;
        cout << fixed << setprecision(2);
        cout << "Salary: " << ref.salary() << endl;
    }

}