# Name: Jerry Ramos
# Assignment: Numerology
# Reflection:
# Share what you liked about this assignment?
# -I liked seeing how refactoring the class to pre-compute everything in __init__ made the getter methods much simpler and faster.
# Share what you struggled with?
# -Understanding how the ASCII modulo math converts letters to numbers without a dictionary and ensuring the integer division math worked for reducing multi-digit numbers.
# In your own words describe how decoration works & how does it help coders write better code?
# -A decorator wraps an existing function or method to extend its behavior without changing its core logic. Using @property lets coders access getter methods just like regular attributes, keeping the code cleaner, easier to read, and safer from accidental changes.
# Share exactly 2 things you learned on this assignment:
# 1. How to pre-compute values once inside __init__ using single-pass loops so getter methods only return stored attributes.
# 2. How to use ASCII math with ord() and modulo arithmetic (% and //) to replace dictionaries and string-looping shortcuts.


class Numerology:

    def __init__(self, sName, sDOB):
        self.__sName = sName.upper()
        self.__sDOB = sDOB

        iSoulTotal = 0
        iPersonalityTotal = 0
        for sChar in self.__sName:
            if sChar.isalpha():
                iCharValue = self.__convertCharToInteger(sChar)
                if sChar in "AEIOU":
                    iSoulTotal += iCharValue
                else: iPersonalityTotal += iCharValue

        self.__iSoulNumber = self.__reduceNumber(iSoulTotal)
        self.__iPersonalityNumber = self.__reduceNumber(iPersonalityTotal)
        self.__iPowerName = self.__reduceNumber(self.__iSoulNumber + self.__iPersonalityNumber)

        sNormalizedDOB = self.__sDOB.replace("/", "-")
        sMonth, sDay, sYear = sNormalizedDOB.split("-")

        iLifePathTotal = sum(int(sDigit) for sDigit in(sMonth + sDay + sYear))
        iBirthDayTotal = sum(int(sDigit) for sDigit in sDay)
        iAttitudeTotal= sum(int(sDigit) for sDigit in (sMonth + sDay))

        self.__iLifePathNumber = self.__reduceNumber(iLifePathTotal)
        self.__iBirthDayNumber = self.__reduceNumber(iBirthDayTotal)
        self.__iAttitudeNumber = self.__reduceNumber(iAttitudeTotal)

    def __convertCharToInteger(self, sCharacter):
        if sCharacter.isalpha():
            return ((ord(sCharacter.upper()) - 65) % 9) + 1
        return 0

    def __reduceNumber(self, iNumber):
        while iNumber > 9:
            iNumber = (iNumber % 10) + (iNumber // 10)
        return iNumber

    def getName(self):
        return self.__sName

    def getBirthdate(self):
        return self.__sDOB

    def getLifePath(self):
        return self.__iLifePathNumber

    def getBirthDay(self):
        return self.__iBirthDayNumber

    def getAttitude(self):
        return self.__iAttitudeNumber

    def getSoul(self):
        return self.__iSoulNumber

    def getPersonality(self):
        return self.__iPersonalityNumber

    def getPowerName(self):
        return self.__iPowerName
