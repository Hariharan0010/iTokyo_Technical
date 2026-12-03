#include<iostream>
using namespace std;
class PracticeScore{
    private:
        int score;
    public:
        PracticeScore(){score=0;}
        void awardPoint(int s){score=s*10;}
        int getScore(){return score;}
};

int main(){

    int corrrect_answer;
    cout<<"Correct answers: ";cin>>corrrect_answer;
    if(corrrect_answer>=0 && corrrect_answer < 11){
        PracticeScore p;
        p.awardPoint(corrrect_answer);
        cout<<"Score: "<<p.getScore();
    }else{
        cout<<"There are only 10 question to answer.";
    }
    

}