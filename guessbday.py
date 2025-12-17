#Luke Chandler
#Getting multiple inputs from user to guess a birthday

day = 0

print("Is your birthday in SET1?")
print("1 3 5 7")
print("9 11 13 15")
print("17 19 21 23")
print("25 27 29 31")
answer = int(input("Enter 0 for No, or 1 for Yes:"))

if answer == 1:
    day += 1

print("\nIs your birthday in SET2?")
print("2 3 6 7")
print("10 11 14 15")
print("18 19 22 23")
print("26 27 30 31")
answer = int(input("Enter 0 for No, or 1 for Yes:"))

if answer == 1:
    day +=2

print("\nIs your birthday in SET3?")
print("4 5 6 7")
print("12 13 14 15")
print("20 21 22 23")
print("28 29 30 31")
answer = int(input("Enter 0 for No, or 1 for Yes:"))

if answer == 1:
    day += 4

print("\nIs your birthday in SET4?")
print("8 9 10 11")
print("12 13 14 15")
print("24 25 26 27")
print("28 29 30 31")
answer = int(input("Enter 0 for No, or 1 for Yes:"))

if answer == 1:
    day += 8

print("\nIs your birthday in SET5?")
print("16 17 18 19")
print("20 21 22 23")
print("24 25 26 27")
print("28 29 30 31")
answer = int(input("Enter 0 for No, or 1 for Yes:"))

if answer == 1:
    day += 16

print("\nYour birthday is on the", day)


