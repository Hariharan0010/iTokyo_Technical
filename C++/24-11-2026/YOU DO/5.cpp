#include <iostream>
using namespace std;

class CouponWallet
{
private:
    int balance;

public:
    CouponWallet(int b)
    {
        balance = b;
    }
    void redeem(int coupons, int walletNo)
    {
        if (coupons > 0 && coupons <= balance)
        {
            balance -= coupons;
            cout << "Accepted | Wallet "
                 << walletNo
                 << " balance: "
                 << balance << endl;
        }
        else
        {
            cout << "Rejected | Wallet "
                 << walletNo
                 << " balance: "
                 << balance << endl;
        }
    }
};

int main()
{
    int balance1, balance2;
    cout << "Enter the opening balance for Wallet 1: ";
    cin >> balance1;
    cout << "Enter the opening balance for Wallet 2: ";
    cin >> balance2;
    CouponWallet wallet1(balance1);
    CouponWallet wallet2(balance2);
    int count, coupons;
    cout << "Enter the request count for Wallet 1: ";
    cin >> count;
    for (int i = 1; i <= count; i++)
    {
        cout << "Enter coupons for Wallet 1, request "<< i << ": ";
        cin >> coupons;
        wallet1.redeem(coupons, 1);
    }
    cout << "Enter the request count for Wallet 2: ";
    cin >> count;
    for (int i = 1; i <= count; i++)
    {
        cout << "Enter coupons for Wallet 2, request "<< i << ": ";
        cin >> coupons;
        wallet2.redeem(coupons, 2);
    }
}