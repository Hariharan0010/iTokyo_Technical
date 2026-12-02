#include <iostream>
#include <string>
using namespace std;

class Reception {
public:
    
    void welcome(string name) {
        cout << "Welcome " << name << endl;
    }

    
    void welcome(string name, string department) {
        cout << "Welcome " << name << " to " << department << endl;
    }
};

int main() {
    int choice;
    string name, department;
    Reception r; 

    cout << "1. Name only\n";
    cout << "2. Name and department\n";
    cout << "Enter choice: ";
    cin >> choice;

    if (choice == 1) {
        cout << "Enter visitor name: ";
        cin >> name;
        r.welcome(name);
    } 
    else if (choice == 2) {
        cout << "Enter visitor name: ";
        cin >> name;
        cout << "Enter department: ";
        cin >> department;
        r.welcome(name, department);
    } 
    else {
        cout << "Please enter the correct choice (only 1 or 2)." << endl;
    }
}
