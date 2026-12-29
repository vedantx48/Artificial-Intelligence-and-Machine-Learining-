def Square(Numbers):
    Result = list(map(lambda No: No * No, Numbers))

    return Result


def main():
    Numbers = [2, 3, 4, 5]

    Result = Square(Numbers)

    print("Squares:", Result)


if __name__ == "__main__":
    main()