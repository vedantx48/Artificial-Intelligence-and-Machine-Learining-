def OddNumbers(Numbers):
    Result = list(filter(lambda No: No % 2 != 0, Numbers))

    return Result


def main():
    Numbers = [1, 2, 3, 4, 5, 6]

    Result = OddNumbers(Numbers)

    print("Odd numbers:", Result)


if __name__ == "__main__":
    main()