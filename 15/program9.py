from functools import reduce

def Multiplication(Numbers):
    Result = reduce(lambda No1, No2: No1 * No2, Numbers)

    return Result


def main():
    Numbers = [2, 3, 4, 5]

    Result = Multiplication(Numbers)

    print("Product:", Result)


if __name__ == "__main__":
    main()