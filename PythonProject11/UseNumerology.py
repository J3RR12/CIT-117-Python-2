# Name: Jerry L. Ramos Cintron
# Assignment: Numerology Classes
# Reflection:
# What I liked: Testing different names and birthdates quickly once the Numerology class was imported.
# What I struggled with: Writing input validation to ensure the date had exactly 8 digits and valid separators.
# Previous assignment rewrite: The Planetary Weights assignment could use a Planet class to store each planet's gravity factor and calculate weights via methods instead of a dictionary.
# Two things learned:
# 1. How to import a custom class from another Python file in the same directory.
# 2. How to validate formatted date strings before passing them into an object constructor.


from Numerology import Numerology

def is_valid_date(sDate):
    if "-" in sDate and "/" in sDate:
        return False

    sNormalized = sDate.replace("/", "-")
    lParts = sNormalized.split("-")
    if len(lParts) != 3:
        return False

    sMonth, sDay, sYear = lParts
    if len(sMonth) != 2 or len(sDay) != 2 or len(sYear) != 4:
        return False

    return sMonth.isdigit() and sDay.isdigit() and sYear.isdigit()

def main():

    sName = ""
    while sName.strip() == "":
        sName = input("Test Name: ")
        if sName.strip() == "":
            print("Name cannot be empty. Please try again.")

    sDOB = ""
    while not is_valid_date(sDOB):
        sDOB = input("Test DOB: ").strip()
        if not is_valid_date(sDOB):
            print("Invalid date format. Please enter a full 8-digit date with - or /.")

    oReading = Numerology(sName, sDOB)

    print(f"{'Life Path Number:':<24}{oReading.getLifePath()}")
    print(f"{'Birth Day Number:':<24}{oReading.getBirthDay()}")
    print(f"{'Attitude Day Number:':<24}{oReading.getAttitude()}")
    print(f"{'Soul Number:':<24}{oReading.getSoul()}")
    print(f"{'Personality Number:':<24}{oReading.getPersonality()}")
    print(f"{'Power Name Number:':<24}{oReading.getPowerName()}")

    lBoxLines = [
        f"Client Name: {oReading.getName()}",
        f"Client DOB: {oReading.getBirthdate()}",
        f"Life Path: {oReading.getLifePath()}",
        f"Attitude: {oReading.getAttitude()}",
        f"Birthday: {oReading.getBirthDay()}",
        f"Personality: {oReading.getPersonality()}",
        f"Power Name: {oReading.getPowerName()}",
        f"Soul: {oReading.getSoul()}"
    ]

    iBoxWidth = max(len(sLine) for sLine in lBoxLines) + 12
    print("\n┌" + "─" * iBoxWidth + "┐")
    for sLine in lBoxLines:
        print(f"│{sLine:<{iBoxWidth}}│")
    print("└" + "─" * iBoxWidth + "┘")

main()