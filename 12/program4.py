def NaturalNumbers(iNo):
    iRet=[]

    for i in range(1, iNo + 1):
        iRet.append(i)

    return iRet


def main():
    iValue = int(input("Enter the Number: "))

    iResult = NaturalNumbers(iValue)

    for i in iResult:
        print(i, end=" ")


if __name__ == "__main__":
    main()