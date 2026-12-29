from functools import reduce

def Addition(Numbers):
    Result = reduce(lambda No1, No2: No1 + No2, Numbers)

    return Result


def main():
    Numbers = [10, 20, 30, 40]

    Result = Addition(Numbers)

    print("Addition:", Result)


if __name__ == "__main__":
    main()