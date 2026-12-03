#include <iostream>
#include <iomanip>
using namespace std;

class Delivery
{
protected:
    double weight;

public:
    Delivery(double w)
    {
        weight = w;
    }

    virtual double charge()
    {
        return weight * 50;
    }
};

class PriorityDelivery : public Delivery
{
    double serviceFee;

public:
    PriorityDelivery(double w, double fee)
        : Delivery(w)
    {
        serviceFee = fee;
    }

    double charge() override
    {
        return (weight * 50) + serviceFee;
    }
};

int main()
{
    int choice;
    double weight, fee;
    cout << "1. Standard delivery" << endl;
    cout << "2. Priority delivery" << endl;
    cout << "Enter choice: ";
    cin >> choice;
    cout << "Enter weight: ";
    cin >> weight;
    cout << fixed << setprecision(2);

    if (choice == 1)
    {
        Delivery d(weight);
        Delivery &ref = d;

        cout << "Delivery charge: "
             << ref.charge() << endl;
    }
    else if (choice == 2)
    {
        cout << "Enter service fee: ";
        cin >> fee;
        PriorityDelivery pd(weight, fee);
        Delivery &ref = pd;
        cout << "Delivery charge: "
             << ref.charge() << endl;
    }
}