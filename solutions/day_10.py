import re
from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_10.txt'
packed_items = input_path.read_text(encoding='utf-8')

depth = 0
total = 0

for match in re.finditer(r'\[|\]|[0-9]+', packed_items):
    token = match.group()
    if token == '[':
        depth += 1
    elif token == ']':
        depth -= 1
    else:
        total += int(token) * depth

print(total)
