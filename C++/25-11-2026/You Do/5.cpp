#include <iostream>
using namespace std;

class Badge {
protected:
    int id;

public:
    Badge(int i) {
        id = i;
        cout << "Badge " << id << " created" << endl;
    }

    ~Badge() {
        cout << "Badge " << id << " destroyed" << endl;
    }
};

class TemporaryBadge : public Badge {
public:
    TemporaryBadge(int i) : Badge(i) {
        cout << "Temporary badge " << id
             << " created" << endl;
    }

    ~TemporaryBadge() {
        cout << "Temporary badge " << id
             << " destroyed" << endl;
    }
};

class EventBadge : public TemporaryBadge {
public:
    EventBadge(int i) : TemporaryBadge(i) {
        cout << "Event badge " << id
             << " created" << endl;
    }

    ~EventBadge() {
        cout << "Event badge " << id
             << " destroyed" << endl;
    }
};

int main() {
    {
        EventBadge badge7(7);
        {
            EventBadge badge9(9);
        }
    }
    cout << "Appointment closed" << endl;
}