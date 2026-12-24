def SquareNo(iNo):
    iAns = iNo * iNo
    return iAns

def main():

    iValue1 = int(input("Enter the number :"))
    iRet = SquareNo(iValue1)

    print("Square of given number is :", iRet)

if __name__ == "__main__" :
    main()