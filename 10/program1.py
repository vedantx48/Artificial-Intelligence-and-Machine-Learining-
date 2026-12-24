def MultiplicationTable(iNo) :
    for i in range(1,11,1):
        iMult = i * iNo
        print(iMult)

def main():

    iValue = int(input("Enter the number :"))
    MultiplicationTable(iValue)

if __name__ == "__main__" :
    main()