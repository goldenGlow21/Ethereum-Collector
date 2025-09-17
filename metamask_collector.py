import json
from web3 import Web3

############################################################################
# 1. Connecting Infura RPC
############################################################################

INFURA_URL = "https://mainnet.infura.io/v3/(API Key)"  # Use your own API Key
w3 = Web3(Web3.HTTPProvider(INFURA_URL))

if not w3.is_connected():
    raise Exception("Infura connection failed")

############################################################################
# 2. Address Classification Function
############################################################################

def classify_address(address: str) -> str:
    checksum_address = Web3.to_checksum_address(address)
    code = w3.eth.get_code(checksum_address)

    # check for EOA
    # print(code.hex())         //use if needed
    if Web3.to_hex(code) == "0x":
        return "EOA"

    # check for ERC-20(totalSupply / symbol)
    is_token = False

    ## Part1: totalSupply()
    try:
        total_supply = w3.eth.call({
            "to": checksum_address,
            "data": "0x18160ddd"  # totalSupply()
        })
        if total_supply and int.from_bytes(total_supply, byteorder="big") >= 0:
            is_token = True
    except Exception:
        pass

    ## Part2: symbol()
    try:
        symbol = w3.eth.call({
            "to": checksum_address,
            "data": "0x95d89b41"  # symbol()
        })
        if symbol and symbol != b"":
            is_token = True
    except Exception:
        pass

    if is_token:
        return "Token Contract (ERC-20)"

    # check for ERC-721
    try:
        res = w3.eth.call({
            "to": checksum_address,
            "data": "0x01ffc9a780ac58cd"  # supportsInterface(0x80ac58cd)
        })
        if res and res[-1] == 1:
            return "Token Contract (ERC-721)"
    except Exception:
        pass

    # if none checked:
    return "Smart Contract (non-token)"


############################################################################
# 3. Read the input json file(address)
############################################################################

with open("addresses.json", "r") as f:
    data = json.load(f)

addresses = data.get("addresses", [])

############################################################################
# 4. Save output in real-time to the json file
############################################################################

results = {}

with open("classified_addresses.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

for idx, addr in enumerate(addresses, start=1):
    print(f"[{idx}/{len(addresses)}] Address ongoing classification: {addr}")

    try:
        category = classify_address(addr)
        results[addr] = category
        print(f"  Classification Result: {category}")
    except Exception as e:
        results[addr] = f"Error: {str(e)}"
        print(f"  Error Occured: {e}")

    with open("classified_addresses.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

print("Result stored at: classified_addresses.json")