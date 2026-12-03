#include <iostream>
#include <iomanip>
using namespace std;

class WaterTank {
private:
    int capacity;
    int level;
    double calculatePercentage() {
        return (double)level * 100 / capacity;
    }
public:
    void setData(int c, int l) {
        capacity = c;
        level = l;
    }
    void display() {
        double percent = calculatePercentage();
        cout << fixed << setprecision(2);
        cout << "Fill " << percent << "%" << endl;
        if (percent < 25)
            cout << "Refill required" << endl;
    }
};
int main() {
    WaterTank tank;
    int capacity, level;
    cout << "Enter the tank capacity in litres: ";
    cin >> capacity;
    cout << "Enter the current water level in litres: ";
    cin >> level;
    tank.setData(capacity, level);
    tank.display();
}