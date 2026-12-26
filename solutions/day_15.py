from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_15.txt'
with input_path.open() as puzzle_input:
    target = int(puzzle_input.readline())
    lengths = list(map(int, puzzle_input.readline().split()))

piece_count = len(lengths)
prefix_sums = [0]
for length in lengths:
    prefix_sums.append(prefix_sums[-1] + length)

omitted_target = prefix_sums[-1] - target
sum_limit = max(target, omitted_target)

shortest_left = [piece_count + 1] * (target + 1)
longest_left = [-1] * (omitted_target + 1)
shortest_left[0] = 0
longest_left[0] = 0

fewest_selected = piece_count
most_omitted = 0

for split in range(piece_count + 1):
    split_sum = prefix_sums[split]

    for start in range(split - 1, -1, -1):
        segment_sum = split_sum - prefix_sums[start]
        if segment_sum > sum_limit:
            break

        segment_length = split - start
        if segment_sum <= target and segment_length < shortest_left[segment_sum]:
            shortest_left[segment_sum] = segment_length
        if segment_sum <= omitted_target and segment_length > longest_left[segment_sum]:
            longest_left[segment_sum] = segment_length

    for end in range(split, piece_count + 1):
        segment_sum = prefix_sums[end] - split_sum
        if segment_sum > sum_limit:
            break

        segment_length = end - split
        if segment_sum <= target:
            selected = shortest_left[target - segment_sum] + segment_length
            if selected < fewest_selected:
                fewest_selected = selected

        if segment_sum <= omitted_target:
            left_length = longest_left[omitted_target - segment_sum]
            if left_length >= 0 and left_length + segment_length > most_omitted:
                most_omitted = left_length + segment_length

print(min(fewest_selected, piece_count - most_omitted))
