import sys

def billing(quantity,price):
    return quantity * price

fuel = sys.argv[1]
quantity = int(sys.argv[2])
price = int(sys.argv[3])

print("Total Billinng",billing(quantity,price))