#include <iostream>
#include <iomanip>
using namespace std;

class Ticket
{
protected:
    int quantity;
    double unitPrice;

public:
    Ticket(int q, double p)
    {
        quantity = q;
        unitPrice = p;
    }

    virtual double total()
    {
        return quantity * unitPrice;
    }
};

class SeniorTicket : public Ticket
{
public:
    SeniorTicket(int q, double p)
        : Ticket(q, p)
    {
    }

    double total() override
    {
        return quantity * unitPrice * 0.80;
    }
};

int main()
{
    int choice, quantity;
    double unitPrice;
    cout << "1. Regular" << endl;
    cout << "2. Senior" << endl;
    cout << "3. Compare" << endl;
    cout << "Enter choice: ";
    cin >> choice;
    cout << "Enter quantity: ";
    cin >> quantity;
    cout << "Enter unit price: ";
    cin >> unitPrice;
    cout << fixed << setprecision(2);
    if (choice == 1)
    {
        Ticket t(quantity, unitPrice);
        Ticket &ref = t;
        cout << "Regular total: "
             << ref.total() << endl;
    }
    else if (choice == 2)
    {
        SeniorTicket st(quantity, unitPrice);
        Ticket &ref = st;
        cout << "Senior total: "
             << ref.total() << endl;
    }
    else if (choice == 3)
    {
        Ticket t(quantity, unitPrice);
        SeniorTicket st(quantity, unitPrice);
        Ticket &ref1 = t;
        Ticket &ref2 = st;
        cout << "Regular total: "
             << ref1.total() << endl;
        cout << "Senior total: "
             << ref2.total() << endl;
    }
}