#include<iostream>
using namespace std;
int main(){
    int number=482735;
    int total=0;
    while(number>0){
        int digit =number%10;
        number=number/10;
        
        
        if(digit%2==0){
            continue;
        }

        total = total+digit;

        if(total>10){
            break;
        }

    }

    cout<<total<<" "<<number;
}