# Name: Jerry L. Ramos Cintron
# Assignment: Real Estate and Files
# Reflection:
# I liked breaking the program into reusable functions to group real estate data and print clean tables.
# It was challenging to maintain the strict variable naming conventions with custom prefixes
# and suffixes across all functions, loops, and dictionary lookups.
# I used Python's built-in csv module with csv.reader() to parse the file. I chose it because it
# cleanly splits comma-separated rows into lists without needing third-party packages.
# I used exactly 3 dictionaries (one for City totals, one for Property Type totals, and one for Zip Code totals).
# 1. How to read and extract specific columns from a CSV file using csv.reader() and next().
# 2. How to group and accumulate category totals using a single reusable dictionary function.

import csv
import os

def calculateMedianJRC(fPricesListJRC):
    fPricesListJRC.sort()
    iLengthJRC = len(fPricesListJRC)

    if iLengthJRC % 2 != 0:
        iMiddleIndexJRC = iLengthJRC // 2
        fMedianJRC = float(fPricesListJRC[iMiddleIndexJRC])
    else:
        iUpperIndexJRC = iLengthJRC // 2
        iLowerIndexJRC = iUpperIndexJRC - 1
        fMedianJRC = (fPricesListJRC[iLowerIndexJRC] + fPricesListJRC[iUpperIndexJRC]) / 2.0
    return fMedianJRC

def parseRealEstateFileJRC():
    sCitiesListJRC = []
    sTypesListJRC = []
    sZipsListJRC = []
    fPricesListJRC = []

    sCurrentDirJRC = os.path.dirname(os.path.abspath(__file__))
    sFullFilePathJRC = os.path.join(sCurrentDirJRC, "RealEstateData.csv")

    with open(sFullFilePathJRC, "r") as sFileHandlerJRC:
        sReaderJRC = csv.reader(sFileHandlerJRC)
        sHeaderJRC = next(sReaderJRC)

        iCityIdxJRC = 1
        iZipIdxJRC = 2
        iTypeIdxJRC = 7
        iPriceIdxJRC = 9

        for iIndexJRC, sColumnNameJRC in enumerate(sHeaderJRC):
            sCleanLabelJRC = sColumnNameJRC.lower().strip()
            if "city" in sCleanLabelJRC:
                iCityIdxJRC = iIndexJRC
            elif "zip" in sCleanLabelJRC:
                iZipIdxJRC = iIndexJRC
            elif "type" in sCleanLabelJRC:
                iTypeIdxJRC = iIndexJRC
            elif "price" in sCleanLabelJRC:
                iPriceIdxJRC = iIndexJRC

        for sColumnsJRC in sReaderJRC:
            if not sColumnsJRC or len(sColumnsJRC) <= max(iCityIdxJRC, iZipIdxJRC, iTypeIdxJRC, iPriceIdxJRC):
                continue

            sCityJRC = sColumnsJRC[iCityIdxJRC].strip()
            sZipJRC = sColumnsJRC[iZipIdxJRC].strip()
            sTypeJRC = sColumnsJRC[iTypeIdxJRC].strip()

            try:
                sPriceCleanJRC = sColumnsJRC[iPriceIdxJRC].replace('$', '').replace(',', '').strip()
                fPriceJRC = float(sPriceCleanJRC)
            except (ValueError, IndexError):
                continue

            sCitiesListJRC.append(sCityJRC)
            sZipsListJRC.append(sZipJRC)
            sTypesListJRC.append(sTypeJRC)
            fPricesListJRC.append(fPriceJRC)
    return sCitiesListJRC, sTypesListJRC, sZipsListJRC, fPricesListJRC

def generateGroupedTotalsJRC(sKeysListJRC, fValuesListJRC):
    dTotalsDictJRC = {}

    for iIndexJRC in range(len(fValuesListJRC)):
        sKeyJRC = sKeysListJRC[iIndexJRC]
        fValueJRC = fValuesListJRC[iIndexJRC]

        if sKeyJRC not in dTotalsDictJRC:
            dTotalsDictJRC[sKeyJRC] = fValueJRC
        else:
            dTotalsDictJRC[sKeyJRC] += fValueJRC
    return dTotalsDictJRC

def displayMetricsTableJRC(fMinValJRC, fMaxValJRC, fSumValJRC, fAvgValJRC, fMedianValJRC):
    print ()
    print(f"{'Minimum':<15}{fMinValJRC:>15,.2f}")
    print(f"{'Maximum':<15}{fMaxValJRC:>15,.2f}")
    print(f"{'Sum':<15}{fSumValJRC:>15,.2f}")
    print(f"{'Avg':<15}{fAvgValJRC:>15,.2f}")
    print(f"{'Median':<15}{fMedianValJRC:>15,.2f}")
    print()

def displayCategoryTableJRC(sTitleJRC, dDataDictJRC):
    print(sTitleJRC)
    for sKeyJRC in sorted(dDataDictJRC.keys()):
        print(f"{sKeyJRC:<25}{dDataDictJRC[sKeyJRC]:>15,.2f}")
    print()

def main():
    sCitiesListJRC, sTypesListJRC, sZipsListJRC, fPricesListJRC = parseRealEstateFileJRC()

    if not fPricesListJRC:
        print("Error: No data records were successfully loaded from RealEstateData.csv.")
        return

    dCityTotalsJRC = generateGroupedTotalsJRC(sCitiesListJRC, fPricesListJRC)
    dTypeTotalsJRC = generateGroupedTotalsJRC(sTypesListJRC, fPricesListJRC)
    dZipTotalsJRC = generateGroupedTotalsJRC(sZipsListJRC, fPricesListJRC)

    fMinValJRC = min(fPricesListJRC)
    fMaxValJRC = max(fPricesListJRC)
    fSumValJRC = sum(fPricesListJRC)
    fAvgValJRC = fSumValJRC / len(fPricesListJRC)
    fMedianValJRC = calculateMedianJRC(fPricesListJRC)

    displayMetricsTableJRC(fMinValJRC, fMaxValJRC, fSumValJRC, fAvgValJRC, fMedianValJRC)
    displayCategoryTableJRC("Summary by Property Type:", dTypeTotalsJRC)
    displayCategoryTableJRC("Summary by City:", dCityTotalsJRC)
    displayCategoryTableJRC("Summary by Zip Code:", dZipTotalsJRC)

main()
