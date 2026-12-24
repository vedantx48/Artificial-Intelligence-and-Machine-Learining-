def Factorial(iNo):
    iFact = 1
    for i in range(1,iNo+1):
        iFact = iFact * i
    return iFact

def main():
    iValue = int(input("Enter the number to find its factorial :"))
    iAns = Factorial(iValue)
    print(iAns)
    
if __name__ == "__main__" :
    main()