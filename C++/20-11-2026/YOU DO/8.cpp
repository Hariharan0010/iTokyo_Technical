#include<iostream>
using namespace std;

class WaterTank{
    private:
        int capacity,water;
    public:
        WaterTank(int c,int w){
            capacity=c,water=w;
        }
        int getWater(){
            return water;
        }
        bool fill(int liters){
            if((water+liters)>capacity){
                return false;
            }
            else{
                water = water+liters;
                return true;
            }
        }
        bool use(int liters){
            if(liters>water){
                return false;
            }else{
                water = water - liters;
                return true;
            }
        }
};


int main(){

    int capacity,water,operations;
    cout<<"Capacity: ";cin>>capacity;
    cout<<"Water: ";cin>>water;
    cout<<"Enter 'F' for fill the water on Tank \nEnter 'U' for use the Water from the Tank\n";
    cout<<"No. of operations going to do: ";cin>>operations;
    WaterTank w(capacity,water);
    for(int i=0;i<operations;i++){
        char option;int lit;
        
        cout<<"Opertaion and litter: ";cin>>option>>lit;
        if(option == 'F'){
            if(w.fill(lit)){
                cout<<"Accepted "<<w.getWater()<<endl;
            }else{
                cout<<"Rejected "<<w.getWater()<<endl;
            }
        }else if(option == 'U'){
            if(w.use(lit)){
                cout<<"Accepted "<<w.getWater()<<endl;
            }else{
                cout<<"Rejected "<<w.getWater()<<endl;
            }
        }else{
            cout<<"Chose only the option between F or U.";
            break;
        }
    }
    

}