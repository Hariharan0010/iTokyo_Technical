#include <iostream>
using namespace std;

class LabInventory {
private:
    int stock;

public:
    LabInventory(int s) {
        stock = s;
    }
    void issueKits(int qty) {
        if (qty > 0 && qty <= stock) {
            stock -= qty;
            cout << "Accepted " << stock << endl;
        } else {
            cout << "Rejected " << stock << endl;
        }
    }
};

int main() {
    LabInventory lab(20);
    int n, qty;
    cout << "Enter the number of requests: ";
    cin >> n;
    for (int i = 1; i <= n; i++) {
        cout << "Enter the number of kits for request " << i << ": ";
        cin >> qty;

        lab.issueKits(qty);
    }
}