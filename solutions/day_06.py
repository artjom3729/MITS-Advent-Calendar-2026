from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_06.txt'
stock = {}
unfulfilled = 0

with input_path.open(encoding='utf-8') as input_file:
    for line in input_file:
        line = line.strip()
        if not line:
            break
        name, quantity = line.split(':')
        stock[name] = int(quantity)

    for line in input_file:
        name = line.strip()
        if stock.get(name, 0) > 0:
            stock[name] -= 1
        else:
            unfulfilled += 1

print(unfulfilled)
