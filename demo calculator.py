while True :

    num1 = int(input("Enter the first no. "))
    num2 = int(input("Enter the second no. "))
    print("1.ADD")
    print("2.SUB")
    print("3.MUL")
    print("4.DIV")
    print("5.MOD")
    ch=int(input("ENTER THE OPERATION NO : "))

    match ch :

        case 1 : 
            print("THE ADDITION OF NUMBER : ",(num1+num2))
            break

        case 2 : 
            print("THE SUBTRACTION OF NUMBER : ",(num1-num2))
            break

        case 3 : 
            print("THE MULTIPLICATION OF NUMBER : ",(num1*num2))
            break

        case 4 : 
            if num2 ==0 :
                    print(f" {num1} IT WILL NOT DIVIDE BY 0")
            else:
                print("THE DIVISION OF NUMBER : ",(num1/num2))
            break

        case 5 : 
            print("THE MODULO OF NUMBER : ",(num1%num2))
            break

        case _ :
            print("UNKNOW OPERATION NUMBER (1-5)!!")


