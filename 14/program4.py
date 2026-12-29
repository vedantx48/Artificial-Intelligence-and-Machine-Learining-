MinNo = lambda No1,No2 : False if No1 > No2 else True

def main():
    Value1 = int(input("Enter the first number :"))
    Value2 = int(input("Enter the second number :"))

    Ans = MinNo(Value1,Value2)

    if(Ans == True):
        print(Value1)
    else :
         print(Value2)
    
if __name__ == "__main__" :
    main()