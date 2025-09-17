import csv
import json

input_file = "output.csv"
output_file = "addresses.json"

addresses = []

with open(input_file, "r", newline="", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        addr = row.get("Address")
        if addr:
            addresses.append(addr)

data = {"addresses": addresses}

with open(output_file, "w", encoding="utf-8") as jsonfile:
    json.dump(data, jsonfile, indent=2)

print(f"Finished: -> {output_file}")