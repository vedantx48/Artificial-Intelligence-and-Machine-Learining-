def ReverseNumbers(iNo):
    iRet=[]

    for i in range(iNo,0,-1):
        iRet. append(i)

    return iRet


def main():


    
    iValue = int(input("Enter the number: "))

    iResult = ReverseNumbers(iValue)

    for i in iResult:
        print(i, end=" ")
if __name__ == "__main__":
    main()