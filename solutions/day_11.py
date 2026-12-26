from math import prod
from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_11.txt'

with input_path.open() as input_file:
    next(input_file)
    pieces = {}
    for line in input_file:
        piece_id, pattern = line.split(':')
        pattern = pattern.strip()
        pieces[pattern[0]] = (int(piece_id), pattern[-1])

starting_letter = next(iter(pieces))
current_letter = starting_letter

while True:
    _, current_letter = pieces.pop(current_letter)
    if current_letter == starting_letter:
        break

print(prod(piece_id for piece_id, _ in pieces.values()))
