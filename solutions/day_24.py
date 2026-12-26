from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_24.txt'
with input_path.open(encoding='utf-8') as file:
    wish = file.readline().rstrip('\n')

print(wish[::-1])
