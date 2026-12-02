#include<iostream>
using namespace std;
class Wallet{

    private:
        int balance;
    public:
        Wallet(int b){
            balance=b;
        }
        bool topup(int amount){
            if(amount>0 && amount<=1000 && balance>=0&&balance<=1000){
                int total = amount+balance;
                if(total>0 && total<=1000){
                    balance=amount+balance;
                    return true;
                }
            }else{
                return false;
            }
        }

        bool purchase(int amount){  
            if(amount<balance){
                balance=balance-amount;
                return true;
            }else{
                return false;
            }
        }
        int getBalanace(){
            return balance;
        }
};

int main(){
    int initail;
    cout<<"Initial Balance: ";cin>>initail;cout<<endl;
    Wallet w(initail);
    int no_of_operations;cout<<"No. of operation going to do: ";cin>>no_of_operations;cout<<endl;
    for(int i =0;i<no_of_operations;i++){
        cout<<"For Topup enter T\nFor Purchase enter P"<<endl;

        char selection;cout<<"P/T: ";cin>>selection;
        int amount;cout<<"Amount: ";cin>>amount;cout<<endl;
        if(selection == 'T'){
            if(w.topup(amount)){
                cout<<"Accepted "<<w.getBalanace()<<endl<<endl;
            }else{ 
                cout<<"Rejected "<<w.getBalanace()<<endl<<endl;
            }
        }else if(selection =='P'){
            if(w.purchase(amount)){    
                cout<<"Accepted "<<w.getBalanace()<<endl<<endl;
            }else{ 
                cout<<"Rejected "<<w.getBalanace()<<endl<<endl;
            }
        }
    }
}