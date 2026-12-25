def ChkPerfect(iNo):
    iSum = 0

    for i in range(1, iNo):
        if iNo % i==0:
            iSum = iSum + i
    if iSum == iNo:
        return True
    else:
        return False


def main():


    iValue = int(input("Enter the number: "))

    bRet = ChkPerfect(iValue)

    if bRet == True:
         print("Perfect Number")
    else:
        print("Not a Perfect Number")




if __name__ == "__main__":
    main()