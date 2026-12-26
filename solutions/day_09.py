from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_09.txt'
with input_path.open() as input_file:
    grid = [line.split() for line in input_file]

height = len(grid)
width = len(grid[0])
row, column = 0, 0
row_step, column_step = 0, 1
visited = set()

while 0 <= row < height and 0 <= column < width:
    visited.add((row, column))
    cell = grid[row][column]

    if cell == '\\':
        row_step, column_step = column_step, row_step
    elif cell == '/':
        row_step, column_step = -column_step, -row_step

    row += row_step
    column += column_step

print(len(visited))
