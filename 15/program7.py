def StringFilter(Numbers):
    Result = list(filter(lambda Name: len(Name) > 5, Numbers))

    return Result


def main():
    Numbers = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

    Result = StringFilter(Numbers)

    print("Filtered strings:", Result)


if __name__ == "__main__":
    main()