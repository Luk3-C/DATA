#Luke Chandler
#Creating a dictionary that contains U.S. states as keys

import random

state_capitals = {
"AL": "Montgomery",
"AK": "Juneau",
"AZ":"Phoenix",
"AR": "Little Rock",
"CA": "Sacramento",
"CO" : "Denver",
"CT": "Hartford",
"DE" : "Dover",
"FL" : "Tallahassee",
"GA" : "Atlanta",
"HI": "Honolulu",
"ID" : "Boise",
"IL": "Springfield",
"IN": "Indianapolis",
"IA": "Des Moines",
"KS": "Topeka",
"KY": "Frankfort",
"LA": "Baton Rouge",
"ME": "Augusta",
"MD": "Annapolis",
"MA": "Boston",
"MI": "Lansing",
"MN": "St. Paul",
"MS": "Jackson",
"MO": "Jefferson City",
"MT": "Helena",
"NE": "Lincoln",
"NV": "Carson City",
"NH": "Concord",
"NJ": "Trenton",
"NM": "Santa Fe",
"NY": "Albany",
"NC": "Raleigh",
"ND": "Bismarck",
"OH": "Columbus",
"OK": "Oklahoma City",
"OR": "Salem",
"PA": "Harrisburg",
"RI": "Providence",
"SC": "Columbia",
"SD": "Pierre",
"TN": "Nashville",
"TX": "Austin",
"UT": "Salt Lake City",
"VT": "Montpelier",
"VA": "Richmond",
"WA": "Olympia",
"WV": "Charleston",
"WI": "Madison",
"WY": "Cheyenne"
}

def create_state_capitals_file():
    with open("state_capitals.txt", "w") as file:
        for state, capital in state_capitals.items():
            file.write(f"{state}: {capital}\n")

def read_state_capitals_file():
    with open("state_capitals.txt", "r") as file:
        lines = file.readlines()
        for line in lines:
            state, capital = line.strip().split(": ")
            state_capitals[state] = capital

def get_state_capital(abbreviation):
    return state_capitals.get(abbreviation.upper())





correct_count = 0
incorrect_count = 0

states = list(state_capitals.keys())

for _ in range(10):
    random_state = random.choice(states)
    user_input = input(f"What is the capital of {random_state}? ")

    if user_input.lower() == get_state_capital(random_state).lower():
        print("Correct!\n")
        correct_count += 1
    else:
        print(f"Incorrect. The correct answer is {get_state_capital(random_state)}.\n")
        incorrect_count += 1

print(f"Quiz results: Correct: {correct_count}, Incorrect: {incorrect_count}")

if __name__ == "__main__":
    create_state_capitals_file()
    read_state_capitals_file()
