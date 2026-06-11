from functools import reduce

def add(l1):
    return reduce(lambda x,y : x+y,l1)

def sub(l1):
    return reduce(lambda x,y : x-y,l1)

def mul(l1):
    return reduce(lambda x,y : x*y,l1)

def div(l1):
    if 0 in l1[1:]:
        return"It invalid to divide!!"
     
    return  reduce(lambda x,y : x/y,l1)

def mod(l1):
    if 0 in l1[1:]:
        return"It invalid to divide!!"
     
    return  reduce(lambda x,y : x%y,l1)
    
operater ={1:add,2:sub,3:mul,4:div,5:mod}


while True :
    l1=[]
    i=1
    while (data := input(f"Enter the number {i}(to eixt 'q') : ")) != "q" :
        try:
            l1.append(int(data))
            i+=1
        except ValueError as e:
            print(f"{data} this value not valid!!",e)

    if len(l1) == 0:
        print("NOT ENTER NUMBER !!")
        continue

    print("1.ADD")
    print("2.SUB")
    print("3.MUL")
    print("4.DIV")
    print("5.MOD")

    
    op=int(input("ENTER THE OPERATION NO : "))

    if op not in operater:
        print("Invalid operater number(1-5)!!")
    

    result = operater[op](l1)
    print("THE RESULT IS :",result)

    again = input("DO YOU WANT CALCULATE (Y/N) : ")
    if again.lower() != "y":
        break


