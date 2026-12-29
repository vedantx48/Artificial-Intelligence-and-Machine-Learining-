def CountEven(Numbers):
    Result = len(list(filter(lambda No: No % 2 == 0, Numbers)))

    return Result


def main():
    Numbers = [1, 2, 3, 4, 5, 6, 8]

    Result = CountEven(Numbers)

    print("Count of even numbers:", Result)


if __name__ == "__main__":
    main()