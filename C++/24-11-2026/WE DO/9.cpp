#include <iostream>
using namespace std;

class ParkingLot {
    private:
        int capacity;
        int occupied;

    public:
        ParkingLot() {
            capacity = 20;
            occupied = 0;
        }
    ParkingLot(int c) {
        capacity = c;
        occupied = 0;
    }
    void display(string type) {
        cout << type << " capacity " << capacity
             << ", occupied " << occupied << endl;
    }
};

int main() {
    int customCap;
    cout << "Enter the custom parking capacity: ";
    cin >> customCap;
    ParkingLot standard;
    ParkingLot custom(customCap);
    standard.display("Standard");
    custom.display("Custom");
}