from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_04.txt'

with input_path.open() as puzzle_input:
    digits = puzzle_input.readline()

six_count = 0
pair_count = 0

for digit in digits:
    if digit == '6':
        six_count += 1
    elif digit == '7':
        pair_count += six_count

print(pair_count)
