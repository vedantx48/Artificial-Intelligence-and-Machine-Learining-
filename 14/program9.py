MultiplyNos = lambda No1,No2 : No1 * No2

def main():
    
    Value1 = int(input("Enter the first number to multiply :"))
    Value2 = int(input("Enter the second number to multiply :"))

    Ans = MultiplyNos(No1=Value1,No2=Value2)

    print(Ans)

if __name__ == "__main__" :
    main()