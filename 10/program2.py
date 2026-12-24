def NaturalNumbers(iNo):
    iRet = 0
    for i in range(1,iNo+1):
        iRet = iRet + i
    return iRet

def main():
    iValue = int(input("Enter the number :"))
    iAns = NaturalNumbers(iValue)
    print(iAns)
    
if __name__ == "__main__" :
    main()