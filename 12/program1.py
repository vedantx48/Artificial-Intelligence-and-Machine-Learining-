def ChkVowel (iChar):
    if iChar in 'aeiouAEIOU':
        return True
    else:
        return False


def main():
    iValue = input("Entera character: ")

    bRet = ChkVowel(iValue)
    if bRet == True:
        print("Vowel")
    else:
        print("Consonant")


if __name__ == "__main__":
    main()