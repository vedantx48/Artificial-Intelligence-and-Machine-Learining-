def DisplayGrade(iMarks):


    if iMarks >= 75:
        return "Distinction"

    elif iMarks >= 60:
        return "First Class"

    elif iMarks >=50:
        return "Second Class"


    else:
        return "Faiil"


def main():
    iValue = int(input("Enter Marks : "))

    iResult = DisplayGrade(iValue)

    print("Grade : ", iResult)


if __name__ == "__main__":
        main()