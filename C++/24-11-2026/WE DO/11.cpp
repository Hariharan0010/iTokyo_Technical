#include <iostream>
using namespace std;

class EquipmentCheckout {
private:
    string equipmentName;

public:
    EquipmentCheckout(string name) {
        equipmentName = name;
        cout << "Checked out: " << equipmentName << endl;
    }

    ~EquipmentCheckout() {
        cout << "Returned: " << equipmentName << endl;
    }
};

int main() {
    string name;
    cout << "Enter the equipment name: ";
    cin >> name;
    {
        EquipmentCheckout equipment(name);
        cout << "Practical session in progress" << endl;
    }
    cout << "Checkout record closed" << endl;


}