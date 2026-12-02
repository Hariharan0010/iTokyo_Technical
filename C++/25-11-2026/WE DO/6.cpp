#include<iostream>
using namespace std;
class Site{
    int location_code;
    public:
        Site(int code){
            location_code=code;
        }
        int get(){
            return location_code;
        }
};

class Section: protected Site{
    public:
        Section(int code):Site(code){
        }
        
};

class Shelf:  public Section{
    public:
        Shelf(int code):Section(code){}
        int get_location(){
            return get();
        }
};

int main(){
    int l_code;
    cout<<"Enter the location code: ";cin>>l_code;
    Shelf s(l_code);
    cout<<"Shelf Location: "<<s.get_location();
}