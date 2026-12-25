def AreaRectangle(iLength, iWidth):
    iArea = iLength * iWidth
    return iArea


def main():
    
    
    iValue1 = int(input("Enter length: "))
    
    iValue2 = int(input("Enter widt: "))

    iResult = AreaRectangle(iValue1, iValue2)

    print("Area of rectagle is:", iResult)


if __name__ == "__main__":
    main()