#include <iostream>
#include <string>
using namespace std;

class GPS {
protected:
    int gpsId;
    string gpsStatus;

public:
    GPS(int id, string status) {
        gpsId = id;
        gpsStatus = status;
    }

    string status() {
        return gpsStatus;
    }

    int getId() {
        return gpsId;
    }
};

class Camera {
protected:
    int cameraId;
    string cameraStatus;

public:
    Camera(int id, string status) {
        cameraId = id;
        cameraStatus = status;
    }

    string status() {
        return cameraStatus;
    }

    int getId() {
        return cameraId;
    }
};

class SurveyTablet : public GPS, public Camera {
public:
    SurveyTablet(int gid, string gs, int cid, string cs)
        : GPS(gid, gs), Camera(cid, cs) {}

    void display() {
        cout << "GPS " << GPS::getId()
             << ": " << GPS::status() << endl;

        cout << "Camera " << Camera::getId()
             << ": " << Camera::status() << endl;
    }
};

int main() {
    SurveyTablet tablet(12, "Ready", 33, "Offline");
    tablet.display();
}