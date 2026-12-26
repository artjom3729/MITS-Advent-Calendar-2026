from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_18.txt'

with input_path.open(encoding='utf-8') as file:
    memory_limit = int(file.readline().split(':')[1])
    sizes = list(map(int, file.readline().split(':')[1].split()))

answer = len(sizes)
left = 0
window_sum = 0

for right, size in enumerate(sizes):
    window_sum += size
    while window_sum > memory_limit:
        answer = min(answer, right - left)
        window_sum -= sizes[left]
        left += 1

print(answer)
