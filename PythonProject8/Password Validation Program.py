# Name: Jerry L. Ramos Cintron
# Assignment: Password Validator Program
# Reflection:
# A. I liked learning how to combine multiple string rules into one script.
# B. It was challenging figuring out how to track duplicate characters using only loops and list.
# C. I checked all characters types inside a single for loop instead of using separate loops.
# Learned on this assignment:
# - How to use string methods like .isupper() and isdigit() to check types.
# - How to use lists to gather and print all errors at once.


def get_initials_JRC(sFullNameJRC):

    sNamePartsJRC = sFullNameJRC.split()
    sFirstJRC = ""
    sLastJRC = ""

    if len(sNamePartsJRC) >= 1:
        sFirstJRC = sNamePartsJRC[0][0].lower()
        sLastJRC = sNamePartsJRC[-1][0].lower()
    return sFirstJRC, sLastJRC

def check_password_JRC(sPasswordJRC, sFirstInitJRC, sLastInitJRC):
    sErrorsJRC = []
    iLengthJRC = len(sPasswordJRC)
    if not (8 <= iLengthJRC <= 12):
        sErrorsJRC.append("Password must be between 8 and 12 characters")
    if sPasswordJRC.lower().startswith("pass"):
        sErrorsJRC.append("Password can't start with Pass")

    iUpperCountJRC = 0
    iLowerCountJRC = 0
    iDigitCountJRC = 0
    iSpecialCountJRC = 0
    sSpecialSetJRC = "!@#$%^"

    sSeenCharsJRC = []
    sDuplicateCharsJRC = []

    for sCharJRC in sPasswordJRC:
        sCharLowerJRC = sCharJRC.lower()
        if sCharLowerJRC in sSeenCharsJRC:
            if sCharLowerJRC not in sDuplicateCharsJRC:
                sDuplicateCharsJRC.append(sCharLowerJRC)
        else:
            sSeenCharsJRC.append(sCharLowerJRC)

        if sCharJRC.isupper():
            iUpperCountJRC += 1
        elif sCharJRC.islower():
            iLowerCountJRC += 1
        elif sCharJRC.isdigit():
            iDigitCountJRC += 1
        if sCharJRC in sSpecialSetJRC:
            iSpecialCountJRC += 1

    if iUpperCountJRC < 1:
        sErrorsJRC.append("Password must contain at least 1 uppercase letter")
    if iLowerCountJRC < 1:
        sErrorsJRC.append("Password must contain at least 1 lowercase letter")
    if iDigitCountJRC < 1:
        sErrorsJRC.append("Password must contain at least 1 number")
    if iSpecialCountJRC < 1:
        sErrorsJRC.append("Password must contain at least 1 of these special characters: ! @ # $ % ^")

    sLowerPasswordJRC = sPasswordJRC.lower()
    sCombinedInitials = sFirstInitJRC + sLastInitJRC
    if sCombinedInitials in sLowerPasswordJRC:
        sErrorsJRC.append("Password must not contain user initials")

    if len(sDuplicateCharsJRC) > 0:
        sErrorsJRC.append("These characters appear more than once:")
        for sDupJRC in sDuplicateCharsJRC:
            iDupCountJRC = sPasswordJRC.lower().count(sDupJRC)
            sErrorsJRC.append(f"{sDupJRC} : {iDupCountJRC} times")
    return sErrorsJRC

def main():

    while True:
        sNameJRC = input("Enter full name such as John Smith: ")
        if sNameJRC != "":
            break
    sFirstInitJRC, sLastInitJRC = get_initials_JRC(sNameJRC)

    while True:
        sPasswordJRC = input("Enter new password: ")

        sErrorMessagesJRC = check_password_JRC(sPasswordJRC, sFirstInitJRC, sLastInitJRC)
        if len(sErrorMessagesJRC) > 0:
            for sErrJRC in sErrorMessagesJRC:
                print(sErrJRC)
            print ()
        else:
            print("Password is valid and OK to use.")
            break

main()