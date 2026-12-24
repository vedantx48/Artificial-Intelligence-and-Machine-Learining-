def ChkGreater(iNo1,iNo2):
    if iNo1 > iNo2 :
        print(iNo1," is greater")
    else :
        print(iNo2,"is greater")

def main():
    iValue1 = int(input("Enter the first number :"))
    iValue2 = int(input("Enter the second number :"))

    ChkGreater(iValue1,iValue2)

    
if __name__ == "__main__" :
    main()