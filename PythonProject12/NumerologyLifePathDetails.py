# Name: Jerry Ramos
# Assignment: Numerology Inheritance
# Reflection:
# Share what you liked about this assignment?
# -I liked extending my original Numerology code without having to rewrite or touch the working class file. Seeing how inheritance lets you add new features like LifePathDescription cleanly was very practical.
# Share what you struggled with?
# -At first, I had to be careful to remember to remove the parentheses when switching from getter methods to @property attributes and make sure super().__init__() was called properly.
# In your own words describe how decoration works & how does it help coders write better code?
# -A decorator wraps an existing function or method to add extra behavior without modifying the function's core logic. Using @property lets coders access getter methods just like regular variables, which makes the code cleaner, easier to read, and safer from accidental edits.
# Share exactly 2 things you learned on this assignment:
# 1. How to create a child class that inherits from a parent class and passes data up using super().__init__().
# 2. How to turn traditional getter methods into @property attributes and use a dictionary lookup instead of long if/elif/else statements.

from Numerology import Numerology

class NumerologyLifePathDetails(Numerology):

    def __init__(self, sName, sDOB):
        super().__init__(sName, sDOB)

    @property
    def Name(self):
        return self.getName()

    @property
    def Birthdate(self):
        return self.getBirthdate()

    @property
    def Attitude(self):
        return self.getAttitude()

    @property
    def BirthDay(self):
        return self.getBirthDay()

    @property
    def LifePath(self):
        return self.getLifePath()

    @property
    def Personality(self):
        return self.getPersonality()

    @property
    def PowerName(self):
        return self.getPowerName()

    @property
    def Soul(self):
        return self.getSoul()

    @property
    def LifePathDescription(self):
        dictDescriptions = {
            1: "The Independent: Wants to work/think for themselves",
            2: "The Mediator: Avoids conflict and wants love and harmony",
            3: "The Performer: Likes music, art and to perform or get attention",
            4: "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful",
            5: "The Adventurer: Likes to travel and meet others, often an extrovert",
            6: "The Inner Child: Is meant to be a parent and/or one that is young at heart",
            7: "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality",
            8: "The Executive: Gravitates to money and power",
            9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way",
        }
        return dictDescriptions.get(self.getLifePath(), "Invalid Life Path Number")