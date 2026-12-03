#include<iostream>
using namespace std;
class Bottle{
    private:
        int capacity;
    public:
        Bottle(){
            capacity=500;
        }
        Bottle(int capacit){
            capacity =capacit;
        }
        int getCapacity(){
            return capacity;
        }
};
int main(){
    int capacity;
    cout<<"Custom Capacity: ";cin>>capacity;
    Bottle a,p(capacity);
    cout<<"Standard capacity: "<<a.getCapacity()<<" | Custom Capacity: "<<p.getCapacity();
}