#include<iostream>
using namespace std;

class Vehicle{
    private:
        int ID;
    public:
        Vehicle(int id){
            ID=id;
        }
        int get_ID(){
            return ID;
        }
};

class Bus:public Vehicle{
    private:
        int seat_count;
    public:
        Bus(int id,int seat):Vehicle(id){
            seat_count=seat;
        }
        int get_Bus_Seat_count(){
            return seat_count;
        }
};

class Van:public Vehicle{
    private:
        int payload;
    public:
        Van(int id,int Payload):Vehicle(id){
            payload=Payload;
        }
        int get_Van_payload(){
            return payload;
        }
};


int main(){

    int BUS_ID,Van_ID,seat_count,payload;
    cout<<"Enter the Bus ID: ";cin>>BUS_ID;cout<<"Enter the seat count: ";cin>>seat_count;cout<<"Enter the Van ID: ";cin>>Van_ID;cout<<"Enter Payload in kg: ";cin>>payload;
    Bus B(BUS_ID,seat_count);
    Van V(Van_ID,payload);
    cout<<"Bus "<<B.get_ID()<<" : "<<B.get_Bus_Seat_count()<<endl<<"Van "<<V.get_ID()<<" : "<<V.get_Van_payload();


}