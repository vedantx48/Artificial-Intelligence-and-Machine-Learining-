def Factors(iNo):




    iRet = []

    for i in range(1, iNo + 1):
        if iNo % i == 0:
            iRet.append(i)

    return iRet


def main():


    iValue = int(input("Enter Thhe number: "))

    iResult = Factors(iValue)

    for i in iResult:
        print(i , end = " ")


if __name__ == "__main__":
    main()