from decimal import Decimal

shipments = [
    {
        "shipment_id": "S101",
        "client_id": "C01",
        "expected_charge": 250.50,
        "status": "Delivered",
        "weight": 2.5
    },
    {
        "shipment_id": "S102",
        "client_id": "C02",
        "expected_charge": 450.00,
        "status": "Delivered",
        "weight": 5.0
    },
    {
        "shipment_id": "S103",
        "client_id": "C01",
        "expected_charge": 180.75,
        "status": "RTO",
        "weight": 1.5
    },
    {
        "shipment_id": "S104",
        "client_id": "C03",
        "expected_charge": 620.00,
        "status": "Delivered",
        "weight": 8.0
    },
    {
        "shipment_id": "S105",
        "client_id": "C02",
        "expected_charge": 320.25,
        "status": "Delivered",
        "weight": 3.0
    }
]
totalSum = 0
clientSum = 0
for shipment in shipments:
    print(shipment["shipment_id"])
    sum += shipment["expected_charge"]
    if shipment["client_id"] == "C01":
        clientSum += shipment["expected_charge"]

print(sum)
print(clientSum)

