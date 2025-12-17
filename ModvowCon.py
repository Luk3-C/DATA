#Luke Chandler
#Reading Shakespear and determining vowels and consonants

def vowel(string):
    vowels = {'A', 'E', 'I', 'O', 'U'}
    total = 0
    for stri in string.upper():
        if stri in vowels:
            total += 1
        else:
            total += 0
    return total

def consonant(string):
    consonants = {'B', 'C', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'V', 'W', 'X', 'Y', 'Z'}
    totals = 0
    for str in string.upper():
        if str in consonants:
            totals += 1
        else:
            totals += 0
    return totals

filename = "completeshakespeare.txt"

with open(filename, 'r') as file:
        string = file.read()
        total = vowel(string)
        totals = consonant(string)
        print("Vowels:", total, "Consonants:", totals)

