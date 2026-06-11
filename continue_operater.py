#Accept two number operator from user:
# use a function for each operator 
# handle division by zero don't crash
# loop : ask to calculation again

def add (a,b):
    return a+b
def sub (a,b):
    return a-b
def mul (a,b):
    return a*b
def div(a,b):
    if b == 0:
        return "It invalid to divide!!"
    else :
        return a/b
def mod(a,b):
    if b == 0:
        return "It invalid to divide!!"
    else :
        return a%b

operater ={"+":add,"-":sub,"*":mul,"/":div,"%":mod}

while True:

    num1=int(input("Enter the first no. "))
    num2=int(input("Enter the second no. "))
    op =input("Enter the operater (+,-,*,/,%) : ")

    if op not in operater :
        print("INVALID OPERATER !!")

    result=operater[op](num1,num2)
    print("The result :",result)

    again = input("DO YOU WANT CONTINUE CALCULATE (Y/N) :")
    if again.lower() != "y":
        break