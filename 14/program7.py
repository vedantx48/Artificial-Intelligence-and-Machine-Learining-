CheckDivisible = lambda No : True if No % 5 == 0 else False

def main():
    Value = int(input("Enter the number to check if its divisible by 5 :"))
    Ans = CheckDivisible(Value)
    print(Ans)
if __name__ == "__main__":
    main()