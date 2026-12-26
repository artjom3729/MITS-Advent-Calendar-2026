from bisect import bisect_left
from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_13.txt'

with input_path.open(encoding='utf-8') as puzzle_input:
    allowed_positions = list(map(int, puzzle_input.readline().split()))
    intervals = []
    for line in puzzle_input:
        start, end = map(int, line.split('-'))
        intervals.append((start, end))

intervals.sort(key=lambda interval: interval[1])

sensor_count = 0
last_sensor = 0

for start, end in intervals:
    if last_sensor < start:
        position_index = bisect_left(allowed_positions, end) - 1
        last_sensor = allowed_positions[position_index]
        sensor_count += 1

print(sensor_count)
