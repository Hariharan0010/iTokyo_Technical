#include<iostream>
using namespace std;
class TeamScore
{
private:
    int points;
public:
    TeamScore(){
        points=0;
    }
    int getPoints(){
        return points;
    }
    void addPoints(){
        points =points +1;
    }
};


int main(){
    
    int no_of_responses;
    cout<<"Responses: ";cin>>no_of_responses;
    TeamScore a,b;
    cout<<"Teams: ";

    for(int i=0;i<no_of_responses;i++){
        int team;
        cin>>team;
        if(team == 1){
            a.addPoints();
        }else if(team==2){
            b.addPoints();
        }
    }

    cout<<"Team 1 points "<<a.getPoints()<<" | Team 2 points "<<b.getPoints();

} 