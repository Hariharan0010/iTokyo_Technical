#include <iostream>
using namespace std;

class Pass {
protected:
    int passId;

public:
    Pass(int id) {
        passId = id;
        cout << "Pass " << passId << " created" << endl;
    }

    ~Pass() {
        cout << "Pass " << passId << " destroyed" << endl;
    }
};

class VisitorPass : public Pass {
public:
    VisitorPass(int id) : Pass(id) {
        cout << "Visitor pass created" << endl;
    }

    ~VisitorPass() {
        cout << "Visitor pass destroyed" << endl;
    }
};

int main() {
    {
        VisitorPass outerPass(17);

        {
            VisitorPass innerPass(28);
        }

        cout << "--- Inner scope closed ---" << endl;
    }
    cout << "Orientation closed" << endl;

}