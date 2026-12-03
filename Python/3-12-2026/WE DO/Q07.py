principle = int(input("P = "))
rate = int(input("R = "))
time = int(input("T = "))
simple_intrest= (principle*rate*time)/100;
print("Simple Interest = ₹","{:^3.2f}".format(simple_intrest))