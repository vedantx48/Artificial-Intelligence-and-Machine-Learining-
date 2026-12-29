def DivisibleNumbers(Numbers):
    Result = list(filter(lambda No: No % 3 == 0 and No % 5 == 0, Numbers))

    return Result


def main():
    Numbers = [10, 15, 20, 30, 45, 60, 75]

    Result = DivisibleNumbers(Numbers)

    print("Divisible numbers:", Result)


if __name__ == "__main__":
    main()