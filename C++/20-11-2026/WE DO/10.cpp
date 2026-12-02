#include<iostream>
using namespace std;

class Warehouse{
    private:
        int capacity,stock;
    public:
        Warehouse(int c,int s){
            capacity=c;stock=s;
        }
        int freespace(){
            int freespace = capacity-stock;
            return freespace;
        }
        bool remove(int quantity){
           if(quantity<=stock){stock=stock-quantity;
        return true;} 
            return false;
        }
        bool add(int quantity){
            if(quantity<=freespace()){stock+=quantity;return true;}
            return false;
        }
        int getstock(){
            return stock;
        }

};

int main(){

    int turns,capacity1,capacity2,stock1,stock2,transfer;
    cout<<"Enter A's Capacity: ";cin>>capacity1;
    cout<<"Enter B's Capacity: ";cin>>capacity2;
    cout<<"Enter A's stock: ";cin>>stock1;
    cout<<"Enter B's stock: ";cin>>stock2;
    cout<<endl;
    cout<<"No. of Transfers going to do: ";cin>>turns;
    for(int i=0;i<turns;i++){
        cout<<"Enter Transfers: ";cin>>transfer;
        Warehouse a(capacity1,stock1);
        Warehouse b(capacity2,stock2);
        if(transfer>0 && b.add(transfer) && a.remove(transfer) ){
            cout<<"Accepted A "<<a.getstock()<<" B "<<b.getstock()<<endl;
        }else{
            cout<<"Rejected A "<<a.getstock()<<" B "<<b.getstock()<<endl;
        }
    }

}