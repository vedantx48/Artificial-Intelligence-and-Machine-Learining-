def CheckPrime(iNo) :
    if iNo <= 1 :
        print("The number Prime")
    else :
        for i in range(2,iNo):
            if n % i == 0 :
                print("The number is not Prime")
                break
            else :
                print("The number is Prime")
def main():
    iValue = int(input("Enter the number :"))
    CheckPrime(iValue)
if __name__ == "__main__" :
    main()