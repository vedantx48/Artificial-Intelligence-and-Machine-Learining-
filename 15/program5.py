from functools import reduce

def Maximum(Numbers):
    Result = reduce(lambda No1, No2: No1 if No1 > No2 else No2, Numbers)

    return Result


def main():
    Numbers = [10, 50, 20, 80, 30]

    Result = Maximum(Numbers)

    print("Maximum element:", Result)


if __name__ == "__main__":
    main()