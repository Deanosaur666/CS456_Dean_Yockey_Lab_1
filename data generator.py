"""
I want to generate a 5x50 table (5 columns, 50 rows)
should include ints, floats, strings, bools
something  like:

data = [
{"Name" : "Bob", "ID" : 112, "Smart" : false, ...},
{ ... },
...
]

This data should be saved to a txt file,
so I can easily copy it into the notebook

"""

import random

def WriteFile(filename, text):
    with open(filename, "w") as f:
        f.write(text)
        
def ChooseRandom(l):
    return random.choice(l)

# NAME
def MakeName():
    sylcount = random.randint(2, 4)
    name = ""
    for i in range(sylcount):
        name = name + ChooseRandom(syllables)
    return name.capitalize()
        
syllables = ["ing", "ter", "al", "ed", "es", "tion", "re", "o", "oth",
             "ry", "de", "ver", "ex", "en", "di", "bout", "com", "ple",
             "u", "con", "per", "un", "der", "tle", "ber", "ty", "num"]

# AGE
minAge = 0
maxAge = 120

def Age():
    return random.randint(minAge, maxAge)

# CITY
cities = [ "Ellensburg", "Seattle", "Spokane", "Yakima", "Tacoma",
           "Vancouver", "Bellevue", "Kent", "Everett", "Renton",
           "Federal Way", "Kirkland", "Bellingham", "Kennewick"]

# THREAT LEVEL
def ThreatLevel():
    return random.random() * 5.0

# APPREHENDED
def Apprehended():
    return random.randint(0, 1) == 1

# entry
def MakeEntry():
    entry = "{{ \"Name\": \"{}\", \"Age\": {}, \"City\": \"{}\", \"Threat Level\":{:.2f}, \"Apprehended\":{} }}"
    return entry.format(MakeName(), Age(), ChooseRandom(cities), ThreatLevel(), Apprehended())

text = "data = [\n"
for i in range(50):
    if(i > 0):
        text = text + ",\n"
    text = text + MakeEntry()

text = text + "\n]"

WriteFile("data.txt", text)