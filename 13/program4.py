def Binary(iNo):
    iBin = ""

    while iNo > 0:
        iDigit = iNo % 2
        iBin = str(iDigit) + iBin
        iNo = iNo // 2

    return iBin


def main():
    iValue = int(input("Enter the number: "))

    iResult = Binary(iValue)

    print("Binary equivalent is:", iResult)


if __name__ == "__main__":
    main()