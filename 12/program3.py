def Arithmatic(iNo1, iNo2):
    iAdd = iNo1 + iNo2
    iSub = iNo1 - iNo2
    iMult = iNo1 * iNo2

    if iNo2 !=0:
        iDiv = iNo1 / iNo2
    else:
        iDiv = "Division not possible"

    return iAdd, iSub, iMult, iDiv


def main():
    iValue1 = int(input("Enter firt number: "))
    iValue2 = int(input("Enter second number: "))
    iResult = Arithmatic(iValue1, iValue2)

    print("Addition:", iResult[0])
    print("Subtraction:", iResult[1])
    print("Multiplicaton:", iResult[2])
    print("Division:", iResult[3])


if __name__ == "__main__":
    main()