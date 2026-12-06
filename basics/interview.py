
# amounts = [200, 500, 700, 300]
# high_amounts = [amount for amount in amounts if amount > 500]


# print(high_amounts);        

# def calculate_tax(ammount):
#     return ammount*0.18
# print(calculate_tax(1000))



# calculate_tax = lambda amount: amount*0.18
# print(calculate_tax(1200))

# amounts = [500, 1000, 2000]

# final_amount = list(map(lambda amount : amount*1.18, amounts))
# print(final_amount)


# shipment = [
#     {"id": "s101", "ammount": 500},
#     {"id": "s102", "ammount": 200},
#     {"id": "s104", "ammount": 900}
# ]

# result = sorted(shipment, key=lambda x : x["ammount"])

# print(result)


# try:
#     amount = int(input("Enter amount: "))
#     print(1000/amount)
# except ValueError:
#     print("enter a valid number")
# except ZeroDivisionError:
#     print("Amount can not be zero")
# finally:
#     print("Processing completed")    


# """"
# def validsate_amount(amount):
#     if(amount<0):
#         raise ValueError("Amount cannot be negative")
#     return amount

# print(validsate_amount(0))



# """
# with open("sample.txt", "w") as file:
#     file.write("Hello  Nishant")

# with open("sample.txt", "r") as file:
#     content = file.read()

# print(content)


import csv
from decimal import Decimal

# 1. Create a sample CSV file
sample_rows = [
    {"id": "T101", "status": "SETTLED", "amount": "1250.50"},
    {"id": "T102", "status": "FAILED", "amount": "450.00"},
    {"id": "T103", "status": "SETTLED", "amount": "3200.75"},
]

with open("ledger.csv", mode="w", newline="", encoding="utf-8") as f:
  writer = csv.DictWriter(f, fieldnames=["id", "status", "amount"])
  writer.writeheader()  # Writes: id,status,amount
  writer.writerows(sample_rows)
with open("ledger.csv", mode="r", encoding="utf-8") as f:
    print(f.read())
# 2. Read and process the CSV
total_settled = Decimal("0.00")

with open("ledger.csv", mode="r", newline="", encoding="utf-8") as f:
  reader = csv.DictReader(f)
  for row in reader:
    # Every value read from a CSV is a string by default!
    if row["status"] == "SETTLED":
      total_settled += Decimal(row["amount"])

print(f"Total Settled Amount: {total_settled}")
# Output: Total Settled Amount: 4451.25

numbers = [1,2,3,4,5,6,7,8,9,10]

numbersSquared = [x*x for x in numbers]
even = [x for x in numbers if x%2==0]

