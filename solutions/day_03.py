from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_03.txt'
total_seconds = 0

with input_path.open(encoding='utf-8') as input_file:
    for line in input_file:
        parts = line.strip().split(':')
        minutes, seconds = map(int, parts[-2:])
        total_seconds += minutes * 60 + seconds
        if len(parts) == 3:
            total_seconds += int(parts[0]) * 3600

hours, remaining_seconds = divmod(total_seconds, 3600)
minutes, seconds = divmod(remaining_seconds, 60)
print(f'{hours}:{minutes:02d}:{seconds:02d}')
