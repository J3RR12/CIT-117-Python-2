# Name: Jerry Ramos
# Assignment: Numerology Inheritance
# Reflection:
# Share what you liked about this assignment?
# -I liked how clean and readable the main driver program became once all the old get methods were replaced with @property attributes, making it super easy to display the new Life Path Description.
# Share what you struggled with?
# -Remembering to remove all the trailing parentheses from every getter call in the print statements and keeping the box border aligned with the longer Life Path Description text.
# In your own words describe how decoration works & how does it help coders write better code?
# -A decorator wraps an existing method to extend its behavior without changing its core logic. Using @property lets the main program access class methods like regular variables without parentheses, which keeps the driver code clean, readable, and safer from accidental edits.
# Share exactly 2 things you learned on this assignment:
# 1. How to import and instantiate an inherited child class in a main driver file while keeping all existing input validation intact.
# 2. How to access @property attributes directly without parentheses instead of calling traditional getter methods.

from NumerologyLifePathDetails import NumerologyLifePathDetails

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

    oReading = NumerologyLifePathDetails(sName, sDOB)

    print(f"{'Life Path Number:':<24}{oReading.LifePath}")
    print(f"{'Birth Day Number:':<24}{oReading.BirthDay}")
    print(f"{'Attitude Day Number:':<24}{oReading.Attitude}")
    print(f"{'Soul Number:':<24}{oReading.Soul}")
    print(f"{'Personality Number:':<24}{oReading.Personality}")
    print(f"{'Power Name Number:':<24}{oReading.PowerName}")
    print(f"{'Life Path Description:':<24}{oReading.LifePathDescription}")

    lBoxLines = [
        f"Client Name: {oReading.Name}",
        f"Client DOB: {oReading.Birthdate}",
        f"Life Path: {oReading.LifePath}",
        f"Attitude: {oReading.Attitude}",
        f"Birthday: {oReading.BirthDay}",
        f"Personality: {oReading.Personality}",
        f"Power Name: {oReading.PowerName}",
        f"Soul: {oReading.Soul}",
        f"Life Path Description: {oReading.LifePathDescription}",
    ]

    iBoxWidth = max(len(sLine) for sLine in lBoxLines) + 12
    print("\n┌" + "─" * iBoxWidth + "┐")
    for sLine in lBoxLines:
        print(f"│ {sLine:<{iBoxWidth - 1}}│")
    print("└" + "─" * iBoxWidth + "┘")

main()