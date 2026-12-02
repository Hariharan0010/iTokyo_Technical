#include <iostream>
#include <string>
using namespace std;

class Area {
public:
    int area(int side1) {
        
        return side1*side1;
    }
    int area(double l,double w) {
        
        return l*w;
    }
};

int main() {
    int choice;
    int side;
    double length,width;

    Area a;

    cout << "1. Square\n";
    cout << "2. Rectangle\n";
    cout << "Enter choice: ";
    cin >> choice;

    if (choice == 1) {
        cout << "Enter Side: ";
        cin >> side;
        cout<<"Area: "<<a.area(side)<<" square meters";
    } 
    else if (choice == 2) {
        cout << "Enter Length: ";
        cin >> length;
        cout << "Enter Width: ";
        cin >> width;
        cout<<"Area: "<<a.area(length,width)<<" square meters";
    } 
    else {
        cout << "Please enter the correct choice (only 1 or 2)." << endl;
    }
}
