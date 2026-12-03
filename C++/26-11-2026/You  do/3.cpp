#include <iostream>
using namespace std;

class Notification
{
public:
    void send()
    {
        cout << "General notification" << endl;
    }
};

class EmailNotification : public Notification
{
public:
    void send()
    {
        cout << "Email notification" << endl;
    }
};

int main()
{
    EmailNotification email;
    Notification &ref = email;
    int choice;
    cout << "1. Direct email call" << endl;
    cout << "2. Explicit base call" << endl;
    cout << "3. Base reference call" << endl;
    cout << "Enter choice: ";
    cin >> choice;
    switch (choice)
    {
    case 1:
        email.send();
        break;
    case 2:
        email.Notification::send();
        break;
    case 3:
        ref.send();
        break;
    default:
        cout << "Invalid choice";
    }
}