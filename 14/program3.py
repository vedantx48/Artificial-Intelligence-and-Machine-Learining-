MaxNo = lambda No1,No2 : True if No1 > No2 else False

def main():
    Value1 = int(input("Enter the first number :"))
    Value2 = int(input("Enter the second number :"))

    Ans = MaxNo(Value1,Value2)

    if(Ans == True):
        print(Value1)
    else :
         print(Value2)
    
if __name__ == "__main__":
    main()