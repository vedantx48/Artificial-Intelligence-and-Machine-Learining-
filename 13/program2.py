def AreaCircle(iRadius):
    iArea = 3.14 * iRadius * iRadius
    return iArea


def main():

    
    iValue = int(input("Enter radius"))

    iResult = AreaCircle(iValue)

    print("Area of cirrcle is  :", iResult)


if __name__ == "__main__":
    main()