from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_08.txt'
closing_brackets = {'(': ')', '[': ']', '{': '}', '<': '>'}
points = {')': 3, ']': 5, '}': 7, '>': 11}
total_points = 0

with input_path.open(encoding='utf-8') as input_file:
    for line in input_file:
        expected_closings = []

        for bracket in line.strip():
            if bracket in closing_brackets:
                expected_closings.append(closing_brackets[bracket])
            elif not expected_closings or expected_closings.pop() != bracket:
                total_points += points[bracket]
                break

print(total_points)
