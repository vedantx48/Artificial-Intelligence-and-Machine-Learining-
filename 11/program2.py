def CountNumbers(iNo) :
    iCount = 0
    while(iNo > 0):
        iNo = iNo // 10
        iCount = iCount + 1
        

    return iCount

def main():

    iValue = int(input("Enter the number :"))
    iAns = CountNumbers(iValue)

    print("Count is :",iAns)


if __name__ == "__main__" :
    main()