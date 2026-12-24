def CheckDivisible(iNo):
    if iNo % 3 == 0 and iNo % 5 == 0 :
        return True 
    else :
        return False
    
def main():
    iValue = int(input("Enter the number :"))
    iRet = CheckDivisible(iValue)

    if iRet == True :
        print("The number is divisible by 3 and 5")
    else :
        print("Then number is not divisible by 3 and 5")
        
if __name__ == "__main__" :
    main()