#include <iostream>
using namespace std;

class Base {
public:
    int publicValue;

protected:
    int protectedValue;

public:
    Base() {
        publicValue = 4;
        protectedValue = 6;
    }
};

class PublicDerived : public Base {
public:
    int total() {
        return publicValue + protectedValue;
    }
};

class ProtectedDerived : protected Base {
public:
    int total() {
        return publicValue + protectedValue;
    }
};

class PrivateDerived : private Base {
public:
    int total() {
        return publicValue + protectedValue;
    }

protected:
    int getSum() {
        return publicValue + protectedValue;
    }
};

class FurtherProtected : public ProtectedDerived {
public:
    int total() {
        return publicValue + protectedValue;
    }
};

class FurtherPrivate : public PrivateDerived {
public:
    int total() {
        return getSum();
    }
};

int main() {
    PublicDerived pubObj;
    ProtectedDerived protObj;
    PrivateDerived privObj;
    FurtherProtected fpObj;
    FurtherPrivate fprObj;

    cout << "Public total: " << pubObj.total() << endl;
    cout << "Protected total: " << protObj.total() << endl;
    cout << "Private total: " << privObj.total() << endl;

    cout << "Further Protected total: " << fpObj.total() << endl;
    cout << "Further Private total: " << fprObj.total() << endl;


    cout << "Direct access through PublicDerived: "
         << pubObj.publicValue << endl;


}