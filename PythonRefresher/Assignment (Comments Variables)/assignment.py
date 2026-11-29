"""
- You have $50
- You buy an item that is $15
- With a tax of 3%
- print how much money you have left
"""

money = 50
item = 15
tax = .03

money_left = money - item - (item * tax)

print("Money Left: $" + str(money_left) + " after buying an item that costs $" + str(item) + " with a tax of " + str(tax * 100) + "%")

print("Calculation :" +str(50 - 15 - (15 * .03)))

print("This is for understanding GIT and GITHUB")