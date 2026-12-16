# Name: Jerry L. Ramos Cintron
# Assignment: Numerology Classes
# Reflection:
# What I liked: Organizing the calculations into a single reusable class made the main program much cleaner.
# What I struggled with: Handling both dash and slash separators while keeping all reductions strictly between 1 and 9.
# Previous assignment rewrite: The Planetary Weights assignment could use a Planet class to store each planet's gravity factor and calculate weights via methods instead of a dictionary.
# 2 things learned:
# 1. How to encapsulate helper logic using private methods with double underscores.
# 2. How to separate calculation logic in a class module from user input/output in a main driver file.


class Numerology:
    def __init__(self, sName, sDOB):
        self.__sName = sName.upper()
        self.__sDOB = sDOB

        self.__char_map = {
            "A": 1, "J": 1, "S": 1,
            "B": 2, "K": 2, "T": 2,
            "C": 3, "L": 3, "U": 3,
            "D": 4, "M": 4, "V": 4,
            "E": 5, "N": 5, "W": 5,
            "F": 6, "O": 6, "X": 6,
            "G": 7, "P": 7, "Y": 7,
            "H": 8, "Q": 8, "Z": 8,
            "I": 9, "R": 9
        }
    def __reduceNumber(self, iNumber):
        while iNumber > 9:
            iTempSum = 0
            for sDigit in str(iNumber):
                iTempSum += int(sDigit)
            iNumber = iTempSum
        return iNumber

    def __convertCharToNumber(self, sChar):
        return self.__char_map.get(sChar.upper(), 0)

    def getName(self):
        return self.__sName

    def getBirthdate(self):
        return self.__sDOB

    def getLifePath(self):
        iTotal = 0
        for sChar in self.__sDOB:
            if sChar.isdigit():
                iTotal += int(sChar)
        return self.__reduceNumber(iTotal)

    def getBirthDay(self):
        sNormalizedDOB = self.__sDOB.replace("/", "-")
        sDay = sNormalizedDOB.split("-")[1]
        iTotal = 0
        for sDigit in sDay:
            iTotal += int(sDigit)
        return self.__reduceNumber(iTotal)

    def getAttitude(self):
        sNormalizedDOB = self.__sDOB.replace("/", "-")
        lParts = sNormalizedDOB.split("-")
        sMonthAndDay = lParts[0] + lParts[1]
        iTotal = 0
        for sDigit in sMonthAndDay:
            iTotal += int(sDigit)
        return self.__reduceNumber(iTotal)

    def getSoul(self):
        iTotal = 0
        for sChar in self.__sName:
            if sChar in "AEIOU":
                iTotal += self.__convertCharToNumber(sChar)
        return self.__reduceNumber(iTotal)

    def getPersonality(self):
        iTotal = 0
        for sChar in self.__sName:
            if sChar.isalpha() and sChar not in "AEIOU":
                iTotal += self.__convertCharToNumber(sChar)
        return self.__reduceNumber(iTotal)

    def getPowerName(self):
        iTotal = self.getSoul() + self.getPersonality()
        return self.__reduceNumber(iTotal)