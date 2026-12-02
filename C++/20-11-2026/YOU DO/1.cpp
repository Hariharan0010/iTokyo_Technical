#include<iostream>
using namespace std;
struct Book
{
    string title;int copies;int bookID;
};

int main(){
    string title;int copies;;int BookID;
    cout<<"Enter the Title: ";getline(cin,title);
    cout<<"Enter the Book ID: ";cin>>BookID;
    cout<<"Enter the number of copies: ";cin>>copies;
    Book b;
    b.title=title;
    b.bookID=BookID;
    b.copies=copies;
    cout<<"Title "<<b.title<<" | ID "<<b.bookID<<" | Copies "<<b.copies;
    

}
