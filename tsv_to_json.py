import csv
import json

input_file = "CE.tsv"
output_file = "addresses.json"

addresses = []

with open(input_file, "r", newline="", encoding="utf-8") as tsvfile:
    reader = csv.DictReader(tsvfile, delimiter="\t")
    for row in reader:
        addr = row.get("address")
        if addr:
            addresses.append(addr)

data = {"addresses": addresses}

with open(output_file, "w", encoding="utf-8") as jsonfile:
    json.dump(data, jsonfile, indent=2)

print(f"Finished: -> {output_file}")
