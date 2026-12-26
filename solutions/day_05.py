from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_05.txt'
with input_path.open() as input_file:
    steps = input_file.read().strip()

directions = {'^': (0, -1), 'v': (0, 1), '<': (-1, 0), '>': (1, 0)}
x, y = 0, 0
cleaned_squares = {(x, y)}

for step in steps:
    dx, dy = directions[step]
    x += dx
    y += dy
    cleaned_squares.add((x, y))

print(len(cleaned_squares))
