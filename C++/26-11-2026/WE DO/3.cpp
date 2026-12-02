#include<iostream>
using namespace std;
class Annoucement{
    public:
        void show(){
            cout<<"General Announcement.";
     }
};

class SportsAnnoucement: public Annoucement{
    public: 
     void show(){
         cout<<"Sports Announcement.";
     }
};

int main(){
    int choice;
    cout << "1. General announcement\n";
    cout << "2. Sports announcement\n";
    cout << "2. General Through sports announcement\n";
    cout << "Enter choice: ";
    cin >> choice;
    Annoucement a;
    SportsAnnoucement b;

    if(choice ==1){
        a.show();
    }else if(choice==2){
        b.show();
    }else{
        //a.show();
        // or We can use scope Resolution operator.
        b.Annoucement::show();
    }
}