#include <iostream>
#include <iomanip>
using namespace std;

class PrinterTray
{
private:
    int capacity;
    int currentSheets;

    double percentage()
    {
        return (double)currentSheets / capacity * 100;
    }

public:
    PrinterTray()
    {
        capacity = 200;
    }

    void setCount(int count)
    {
        currentSheets = count;
    }

    void display()
    {
        double percent = percentage();

        cout << "Paper remaining: "
             << fixed << setprecision(2)
             << percent << "%" << endl;

        if (percent < 20)
        {
            cout << "Paper low" << endl;
        }
    }
};

int main()
{
    PrinterTray tray;
    int checks, count;
    cout << "Enter the number of checks: ";
    cin >> checks;
    for (int i = 1; i <= checks; i++)
    {
        cout << "Enter the sheet count for check " << i << ": ";
        cin >> count;

        tray.setCount(count);
        tray.display();
    }

}