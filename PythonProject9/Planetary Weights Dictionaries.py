# Name: Jerry L. Ramos Cintron
# Assignment: Planetary Weights Dictionaries
# Reflection:
# I liked learning how to use pickling to save data so that it persists even after the program closes.
# I struggled with nesting data structures, specifically storing an individual weight dictionary inside the master history dictionary.
# Dictionaries make it very easy to map keys to values, and pickling is a straight forward way to store those structures directly.
# 1. Unpacking dictionary keys and values simultaneously in a for loop using the .items() method.
# 2. How to use pickle.dump and pickle.load to serialize and deserialize Python objects into a binary database file.


import pickle

DICT_PLANET_FACTORS = {
    "Weight on Mercury:": 0.38,
    "Weight on Venus:": 0.91,
    "Weight on our Moon:": 0.165,
    "Weight on Mars:": 0.38,
    "Weight on Jupiter:": 2.34,
    "Weight on Saturn:": 0.93,
    "Weight on Uranus:": 0.92,
    "Weight on Neptune:": 1.12,
    "Weight on Pluto:": 0.066
}

def load_history_JRC(sFilenameJRC):
    dictPlanetHistoryJRC = {}
    try:
        with open(sFilenameJRC, "rb") as fileJRC:
            dictPlanetHistoryJRC = pickle.load(fileJRC)
    except FileNotFoundError:
        pass
    return dictPlanetHistoryJRC

def save_history_JRC(sFilenameJRC, dictPlanetHistoryJRC):
    try:
        with open(sFilenameJRC, "wb") as fileJRC:
            pickle.dump(dictPlanetHistoryJRC, fileJRC)
    except OSError:
        pass

def display_history_JRC(dictPlanetHistoryJRC):
    while True:
        sShowHistoryJRC = input("Would you like to see the history y/n: ").strip().lower()
        if sShowHistoryJRC in ["y", "n"]:
            break
        print("Invalid input. Please enter either 'y' or 'n': ")
    if sShowHistoryJRC == 'y':
        if dictPlanetHistoryJRC:
            for sPersonJRC, dictWeightsJRC in dictPlanetHistoryJRC.items():
                print(f"{sPersonJRC}, here are your weights on our Solar System's planets.")
                for sPlanetLabelJRC, fWeightJRC in dictWeightsJRC.items():
                    print(f"{sPlanetLabelJRC:<20}{fWeightJRC:>10.2f}")
        else:
            print("No previous history records found.")

def get_unique_name_JRC(dictPlanetHistoryJRC):
    while True:
        sNameInputJRC = input("What is your name (enter key to quit) : ").strip()
        if sNameInputJRC == "":
            return ""
        sExistingNamesLowerJRC = [sNameJRC.lower() for sNameJRC in dictPlanetHistoryJRC.keys()]
        if sNameInputJRC.lower() in sExistingNamesLowerJRC:
            print(f"{sNameInputJRC} is already in the history file. Enter a unique name.")
        else:
            return sNameInputJRC

def get_valid_weight_JRC():
    while True:
        try:
            fEarthWeightJRC = float(input("What is your weight : "))
            if fEarthWeightJRC < 0:
                print("Weight cannot be negative. Please try again.")
                continue
            return fEarthWeightJRC
        except ValueError:
            print("Invalid numeric data. Please enter a valid number.")

def compute_and_print_weights_JRC(sNameInputJRC, fEarthWeightJRC):
    dictPersonWeightsJRC= {}
    print(f"{sNameInputJRC}, here are your weights on our Solar System's planets.")

    for sPlanetLabelJRC, fFactorJRC in DICT_PLANET_FACTORS.items():
        fComputedWeightJRC = fEarthWeightJRC * fFactorJRC
        print(f"{sPlanetLabelJRC:<20}{fComputedWeightJRC:>10.2f}")
        dictPersonWeightsJRC[sPlanetLabelJRC] = fComputedWeightJRC
    print()
    return dictPersonWeightsJRC

def main():

    sFilenameJRC = "jrcPlanetaryWeights.db"
    dictPlanetHistoryJRC = load_history_JRC(sFilenameJRC)
    display_history_JRC(dictPlanetHistoryJRC)

    while True:
        sNameInputJRC = get_unique_name_JRC(dictPlanetHistoryJRC)
        if sNameInputJRC == "":
            break
        fEarthWeightJRC = get_valid_weight_JRC()
        dictPersonWeightsJRC = compute_and_print_weights_JRC(sNameInputJRC, fEarthWeightJRC)
        dictPlanetHistoryJRC[sNameInputJRC] = dictPersonWeightsJRC
        save_history_JRC(sFilenameJRC, dictPlanetHistoryJRC)

main()