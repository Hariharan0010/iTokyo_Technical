#include <iostream>
#include <iomanip>
using namespace std;

class Fare
{
protected:
    double baseFare;

public:
    Fare(double fare) : baseFare(fare) {}

    virtual double amount()
    {
        return baseFare;
    }

    virtual ~Fare() {}
};

class ExpressFare : public Fare
{
private:
    double surcharge;

public:
    ExpressFare(double fare, double sur)
        : Fare(fare), surcharge(sur) {}

    double amount() override
    {
        return baseFare + surcharge;
    }
};

int main()
{
    int choice;
    double baseFare, surcharge;

    cout << "1. Standard" << endl;
    cout << "2. Express" << endl;
    cout << "3. Compare" << endl;
    cout << "Enter choice: ";
    cin >> choice;

    if (choice == 1)
    {
        cout << "Enter base fare: ";
        cin >> baseFare;
        Fare standard(baseFare);
        Fare &ref = standard;
        cout << fixed << setprecision(2);
        cout << "Standard fare: " << ref.amount() << endl;
    }
    else if (choice == 2)
    {
        cout << "Enter base fare: ";
        cin >> baseFare;
        cout << "Enter express surcharge: ";
        cin >> surcharge;
        ExpressFare expressFare(baseFare, surcharge);
        Fare &ref = expressFare;
        cout << fixed << setprecision(2);
        cout << "Express fare: " << ref.amount() << endl;
    }
    else if (choice == 3)
    {
        cout << "Enter base fare: ";
        cin >> baseFare;
        cout << "Enter express surcharge: ";
        cin >> surcharge;
        Fare standard(baseFare);
        ExpressFare expressFare(baseFare, surcharge);
        Fare &ref1 = standard;
        Fare &ref2 = expressFare;
        cout << fixed << setprecision(2);
        cout << "Standard fare: " << ref1.amount() << endl;
        cout << "Express fare: " << ref2.amount() << endl;
    }
}