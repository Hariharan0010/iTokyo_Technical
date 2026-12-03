#include<iostream>
using namespace std;
class Delivery{
    private:
        int distancePerKm,ratePerKm;
    public:
        Delivery(int d,int rate){
            distancePerKm=d,ratePerKm=rate;
        }
        int charge(){
            int total = 40+(distancePerKm*ratePerKm);
            return total;
        }
};
int main(){
    int distance,rate_per_km;
    cout<<"Distance: ";cin>>distance;
    cout<<"rate: ";cin>>rate_per_km;
    Delivery d(distance,rate_per_km);
    cout<<"Delivery Charge: "<<d.charge();
}