#Luke Chander
#Computing taxes by gathering filing status and taxable income

taxes = {
    'Single': [(0, 9875), (9876, 40125), (40126, 85525), (85526, 163300), (163301, 207350), (207351, 518400)],
    'Married Filing Jointly': [(0, 19750), (19751, 80250), (80251, 171050), (171051, 326600), (326601, 414700), (414701, 622050)],
    'Married Filing Separately': [(0, 9875), (9876, 40125), (40126, 85525), (85526, 163300), (163301, 207350), (207351, 518400)],
    'Head of Household': [(0, 14100), (14101, 53700), (53701, 85500), (85501, 163300), (163301, 207350), (207351, 518400)]
}

rates = [0.10, 0.12, 0.22, 0.24, 0.32, 0.35, 0.37]

print("Single\nMarried Filing Jointly\nMarried Filing Separately\nHead of Household")

filing_status = input("Enter your filing status:")
taxable_income = float(input("Enter your taxable income: "))

for tax in taxes[filing_status]:
    if tax[0] <= taxable_income <= tax[1]:
        index = taxes[filing_status].index(tax)
        break

money = 0
for i in range(index + 1):
    if i == index:
        money += rates[i] * (taxable_income - tax[0] + 1)
    else:
        money += rates[i] * (taxes[filing_status][i][1] - taxes[filing_status][i][0] +1)

print("The amount of taxes you owe is: $", round(money, 2))
