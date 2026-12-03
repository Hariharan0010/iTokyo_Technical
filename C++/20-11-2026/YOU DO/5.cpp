#include<iostream>
using namespace std;
class RoomSetting{
    private:    
        int temperature;
    public:
        RoomSetting(){
            temperature=24;
        }
        bool setTemperature(int value){
            if(value>=16 && value<=35){
                temperature=value;
                return true;
            }else{
                return false;
            }
        }
        int getTemperature(){
            return temperature;
        }
};
int main(){
    int Attempts,temprature;
    cout<<"Enter the number of attempts going to do: ";cin>>Attempts;
    RoomSetting r;
    for(int i=0;i<Attempts;i++){
        cout<<"Enter the Temperature: ";cin>>temprature;
        if(r.setTemperature(temprature)){
            cout<<"Accepted "<<r.getTemperature()<<endl;
        }
        else{
            cout<<"Rejected "<<r.getTemperature()<<endl;
        }
    }
    
}