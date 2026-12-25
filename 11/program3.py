def SumDigits(iNo):
    iSum = 0

    while iNo > 0:
        iDigit = iNo % 10
        iSum = iSum + iDigit
        iNo = iNo // 10

    return iSum


def main():
    iValue = int(input("Enter the number: "))

    iResult = SumDigits(iValue)

    print("Sum of digits is:", iResult)


if __name__ == "__main__":
    main()