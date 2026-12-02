#include <iostream>
using namespace std;

class Hall {
private:
    int capacity;
    int booked;

public:
    
    Hall(int c) {
        capacity = c;
        booked = 0;
    }

    bool book(int seats) {
        
        if (seats > 0 && (booked + seats) <= capacity) {
            booked += seats;
            return true;
        }
        return false;
    }

    bool cancel(int seats) {
        
        if (seats > 0 && seats <= booked) {
            booked -= seats;
            return true;
        }
        return false;
    }

    int available() {
        return capacity - booked;
    }
};

int main() {
    int capacity, no_of_operations;
    if (!(cin >> capacity >> no_of_operations)) return 0;

    Hall h(capacity);

    for (int i = 0; i < no_of_operations; i++) {
        char op;
        int seats;
        cin >> op >> seats;

        bool success = false;
        if (op == 'B') {
            success = h.book(seats);
        } else if (op == 'C') {
            success = h.cancel(seats);
        }

        if (success) {
            cout << "Accepted " << h.available() << "\n";
        } else {
            cout << "Rejected " << h.available() << "\n";
        }
    }

    return 0;
}
