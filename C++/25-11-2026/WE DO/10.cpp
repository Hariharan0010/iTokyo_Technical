#include <iostream>
using namespace std;

class TrainingCertificate {
protected:
    int certificateId;

public:
    TrainingCertificate(int id) {
        certificateId = id;
    }

    int getId() {
        return certificateId;
    }
};

class GatePermit {
protected:
    int permitId;

public:
    GatePermit(int id) {
        permitId = id;
    }

    int getId() {
        return permitId;
    }
};

class FieldWorker : public TrainingCertificate, public GatePermit {
public:
    FieldWorker(int certId, int permitId)
        : TrainingCertificate(certId),
          GatePermit(permitId) {}

    void checkEligibility() {
        int requiredCertificate = 12;
        int requiredPermit = 36;

        bool certValid =
            (TrainingCertificate::getId() == requiredCertificate);

        bool permitValid =
            (GatePermit::getId() == requiredPermit);

        cout << "Certificate "
             << TrainingCertificate::getId() << endl;

        cout << "Permit "
             << GatePermit::getId() << endl;

        cout << "Certificate "
             << (certValid ? "valid" : "invalid") << endl;

        cout << "Permit "
             << (permitValid ? "valid" : "invalid") << endl;

        cout << "Eligible: "
             << ((certValid && permitValid) ? "yes" : "no")
             << endl;
    }
};

int main() {
    int certId, permitId;
    cout << "Enter the certificate ID: ";
    cin >> certId;
    cout << "Enter the permit ID: ";
    cin >> permitId;
    FieldWorker worker(certId, permitId);
    worker.checkEligibility();
}