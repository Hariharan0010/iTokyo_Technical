#include<iostream>
using namespace std;
class FruitPurchase
{
    public:
        int quantity,unitPrice;
        int totalCost(){
            int total = quantity*unitPrice;
            return total;
        }
};

int main(){
    int quantity,unitprice;
    cout<<"Quantity: ";cin>>quantity;
    cout<<"unit price: ";cin>>unitprice;
    
    FruitPurchase f;
    f.quantity=quantity;f.unitPrice=unitprice;
    cout<<"Total cost: "<<f.totalCost();

}