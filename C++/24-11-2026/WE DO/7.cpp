#include <iostream>
using namespace std;

class AttendanceCounter {
private:
    int count;
public:
    AttendanceCounter() {
        count = 0;
    }
    void arrival() {
        count++;
    }
    void display(const string& msg) {
        cout << msg << " " << count << endl;
    }
};
int main() {
    AttendanceCounter obj;
    int arrivals;
    obj.display("Before");
    cout << "Enter the number of arrivals: ";
    cin >> arrivals;
    for (int i = 0; i < arrivals; i++) {
        obj.arrival();
    }
    obj.display("After");
}