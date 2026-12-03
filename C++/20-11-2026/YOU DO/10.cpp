#include <iostream>
using namespace std;

class Bus {
private:
    int capacity;
    int passengers;

public:
    Bus(int c, int p) {
        capacity = c;
        passengers = p;
    }

    int getPassengers() {
        return passengers;
    }

    int seatsAvailable() {
        return capacity - passengers;
    }

    bool board(int count) {
        if (count <= 0 || count > seatsAvailable()) {
            return false;
        }

        passengers += count;
        return true;
    }

    bool leave(int count) {
        if (count <= 0 || count > passengers) {
            return false;
        }

        passengers -= count;
        return true;
    }
};

int main() {
    int capA, passA, capB, passB, moves;

    cout << "Bus A Capacity and Passengers: ";
    cin >> capA >> passA;

    cout << "Bus B Capacity and Passengers: ";
    cin >> capB >> passB;

    cout << "Number of moves: ";
    cin >> moves;

    Bus A(capA, passA);
    Bus B(capB, passB);

    for (int i = 0; i < moves; i++) {
        int group;

        cout << "Group size: ";
        cin >> group;

        bool success = false;

        if (group > 0 &&
            group <= A.getPassengers() &&
            group <= B.seatsAvailable()) {

            A.leave(group);
            B.board(group);
            success = true;
        }

        if (success) {
            cout << "Accepted ";
        } else {
            cout << "Rejected ";
        }

        cout << "A" << A.getPassengers()
             << " B" << B.getPassengers() << endl;
    }

}