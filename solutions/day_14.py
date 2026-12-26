from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_14.txt'
switches = {}

with input_path.open(encoding='utf-8') as input_file:
    for line in input_file:
        name, description = line.split(':')
        left, right, direction = description.split()
        if direction == '<':
            switches[name] = left, right
        else:
            switches[name] = right, left

position = 'START'
ball_number = 10**15

while position in switches:
    initial_child, opposite_child = switches[position]
    if ball_number % 2 == 1:
        position = initial_child
        ball_number = (ball_number + 1) // 2
    else:
        position = opposite_child
        ball_number //= 2

print(position)
