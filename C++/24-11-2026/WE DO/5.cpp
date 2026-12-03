#include <iostream>
using namespace std;

class EventBooking {
private:
    int seats;
public:
    EventBooking() {
        seats = 30;
    }
    void book(int req) {
        if (req > 0 && req <= seats) {
            seats -= req;
            cout << "Accepted " << seats << endl;
        } else {
            cout << "Rejected " << seats << endl;
        }
    }
};

int main() {
    EventBooking event;
    int n, req;
    cout << "Enter the number of requests: ";
    cin >> n;
    for (int i = 1; i <= n; i++) {
        cout << "Enter the number of seats for request " << i << ": ";
        cin >> req;
        event.book(req);
    }
}