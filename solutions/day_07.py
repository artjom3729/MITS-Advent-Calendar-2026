from pathlib import Path


input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_07.txt'

with input_path.open() as puzzle_input:
    cashier_count = int(puzzle_input.readline())
    multipliers = list(map(int, puzzle_input.readline().split()))
    available_times = [0] * cashier_count
    customer_counts = [0] * cashier_count

    for line in puzzle_input:
        arrival_time, duration = map(int, line.split())
        finish_times = [
            max(arrival_time, available_time) + duration * multiplier
            for available_time, multiplier in zip(available_times, multipliers)
        ]
        earliest_finish = min(finish_times)
        cashier = finish_times.index(earliest_finish)
        available_times[cashier] = earliest_finish
        customer_counts[cashier] += 1

print(*customer_counts)
