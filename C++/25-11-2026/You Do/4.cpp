#include <iostream>
using namespace std;

class Printer {
private:
    int jobCount;

public:
    Printer() {
        jobCount = 0;
    }

    void report() {
        cout << "Printer: Online" << endl;
    }

    void addJob() {
        jobCount++;
    }

    int jobs() {
        return jobCount;
    }
};

class Scanner {
private:
    int jobCount;

public:
    Scanner() {
        jobCount = 0;
    }

    void report() {
        cout << "Scanner: Online" << endl;
    }

    void addJob() {
        jobCount++;
    }

    int jobs() {
        return jobCount;
    }
};

class OfficeMachine : public Printer, public Scanner {
};

int main() {
    OfficeMachine om;
    om.Printer::report();
    om.Scanner::report();
    int n;
    char cmd;
    cout << "Enter number of commands: ";
    cin >> n;
    cout << "Enter commands (P/S): ";
    for (int i = 0; i < n; i++) {
        cin >> cmd;
        if (cmd == 'P')
            om.Printer::addJob();
        else if (cmd == 'S')
            om.Scanner::addJob();
    }
    cout << "Print jobs: "
         << om.Printer::jobs() << endl;
    cout << "Scan jobs: "
         << om.Scanner::jobs() << endl;
}