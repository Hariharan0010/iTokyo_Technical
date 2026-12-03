#include <iostream>
using namespace std;

class ShopItem {
private:
    int stock;
    int soldCount;

public:
    ShopItem(int initialStock) {
        stock = initialStock;
        soldCount = 0;
    }

    bool receive(int quantity) {
        if (quantity <= 0) {
            return false;
        }

        stock += quantity;
        return true;
    }

    bool sell(int quantity) {
        if (quantity <= 0 || quantity > stock) {
            return false;
        }

        stock -= quantity;
        soldCount += quantity;
        return true;
    }

    int getStock() {
        return stock;
    }

    int getSoldCount() {
        return soldCount;
    }
};

int main() {
    int initialStock, operations;

    cout << "Initial Stock: ";
    cin >> initialStock;

    cout << "Number of operations: ";
    cin >> operations;

    ShopItem item(initialStock);

    for (int i = 0; i < operations; i++) {
        char option;
        int quantity;

        cout << "Operation and Quantity: ";
        cin >> option >> quantity;

        bool result = false;

        if (option == 'R') {
            result = item.receive(quantity);
        }
        else if (option == 'S') {
            result = item.sell(quantity);
        }
        else {
            cout << "Invalid Operation" << endl;
            continue;
        }

        if (result) {
            cout << "Accepted ";
        } else {
            cout << "Rejected ";
        }

        cout << "stock " << item.getStock()
             << " sold " << item.getSoldCount() << endl;
    }

 
}