from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_02.txt'
snow_depth = 0

with input_path.open() as puzzle_input:
    for line in puzzle_input:
        temperature, snowfall = map(int, line.split())
        if temperature <= 0:
            snow_depth += snowfall
        else:
            snow_depth = max(0, snow_depth - 2 * temperature)

print(snow_depth)
