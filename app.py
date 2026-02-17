# user sa input laa ga or then ek condition agr use ki age >=18 then vote daa sakhta hai else wo vte ni./

age = eval(input("enter your age : "))
if age>=18:
    print("you are eligible for vote")
else:
    print("you are not eligible for vote")

# ek number lana ha then check k wo odd ha ya even

num = eval(input("enter a number: "))

if(num%2==0):
    print("its an even number ")
if(num%2==1):
    print("its an odd number")
