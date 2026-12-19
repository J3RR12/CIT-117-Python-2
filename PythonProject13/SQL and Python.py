# Name: Jerry L. Ramos Cintron
# Assignment: SQL and Python
# Reflection:
# Share what you liked about this assignment?
# -I liked seeing how Python can automate reading raw text files and loading them into a relational database, making it easy to query and analyze structured data programmatically.
# Share what you struggled with?
# -I initially had to be careful about skipping the header row in each text file, converting string values into the proper integer and float types, and ensuring duplicate records are not inserted when the script runs more than once.
# In your own words describe how decoration works & how does it help coders write better code?
# -In Python, a decorator is a function that wraps another function to extend or modify its behavior without changing the original function's source code. It helps coders write cleaner, reusable code by separating cross-cutting tasks from the core logic.
# In your own words how does the DDL and DML Statements work and how you used them?
# -DDL defines and modifies the structure of database objects, I used DDL with CREATE TABLE statements to build the Employee, Pay, and SocialSecurityMin schemas. DML manages the data stored inside those tables, I used DML with INSERT INTO statements to load records from the text files and SELECT statements to retrieve and join the data.
# In your own words describe how the SQL Select Joins work in your code?
# -SQL JOIN clauses combine rows from multiple tables based on matching key columns. In my code, I joined Employee to Pay using EmployeeID, and then joined Pay to SocialSecurityMin using the Year column so each employee's annual earnings could be compared directly against that year's minimum threshold.
# Share exactly 2 things you learned on this assignment:
# 1. How to use Python's sqlite3 module with parameterized queries (?) to safely import text file data into SQLite tables while preventing duplicate insertions.
# 2. How to write multi-table SQL JOIN queries to link related datasets together and evaluate row-by-row business rules in Python.

import sqlite3


class RetirementRecord:
    def __init__(self, sName, iYear, fEarnings, fMinimum):
        self.__sName = sName
        self.__iYear = iYear
        self.__fEarnings = fEarnings
        self.__fMinimum = fMinimum

    @property
    def sInclude(self):
        return "Yes" if self.__fEarnings >= self.__fMinimum else "No"

    def get_row(self):
        return f"{self.__sName:<22}{self.__iYear:<8}{self.__fEarnings:>12,.2f}{self.__fMinimum:>14,.2f} {self.sInclude}"


def load_file(curDb, sFile, sSql, lstTypes):
    with open(sFile, "r") as fileIn:
        next(fileIn)
        for sLine in fileIn:
            lstParts = sLine.strip().split(",")
            curDb.execute(sSql, [fnType(sVal) for fnType, sVal in zip(lstTypes, lstParts)])


def main():
    connDb = sqlite3.connect("retirement.db")
    curDb = connDb.cursor()

    curDb.execute("CREATE TABLE IF NOT EXISTS Employee (EmployeeID INTEGER PRIMARY KEY, Name TEXT)")
    curDb.execute("CREATE TABLE IF NOT EXISTS Pay (EmployeeID INTEGER, year INTEGER, Earnings REAL)")
    curDb.execute("CREATE TABLE IF NOT EXISTS SocialSecurityMin (Year INTEGER PRIMARY KEY, Minimum REAL)")

    curDb.execute("SELECT COUNT(*) FROM Employee")
    iRowCount = curDb.fetchone()[0]

    if iRowCount == 0:
        load_file(curDb, "Employee.txt", "INSERT INTO Employee VALUES (?, ?)", [int, str])
        load_file(curDb, "Pay.txt", "INSERT INTO Pay VALUES (?, ?, ?)", [int, int, float])
        load_file(curDb, "SocialSecurityMinimum.txt", "INSERT INTO SocialSecurityMin VALUES (?, ?)", [int, float])
        connDb.commit()

    sSqlQuery = """
        SELECT e.Name, p.year, p.Earnings, s.Minimum
        FROM Employee e
        JOIN Pay p ON e.EmployeeID = p.EmployeeID
        JOIN SocialSecurityMin s ON p.year = s.Year
        ORDER BY e.Name, p.year
    """
    curDb.execute(sSqlQuery)

    print(f"{'Employee Name':<22}{'Year':<8}{'Earnings':>12}{'Minimum':>14} {'Include'}")
    for sName, iYear, fEarnings, fMinimum in curDb.fetchall():
        objRecord = RetirementRecord(sName, iYear, fEarnings, fMinimum)
        print(objRecord.get_row())

    connDb.close()


main()