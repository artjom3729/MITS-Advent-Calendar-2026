from functools import cache
from pathlib import Path


def main():
    input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_16.txt'
    with input_path.open() as input_file:
        piles = [list(map(int, line.split())) for line in input_file]

    pile_sizes = tuple(map(len, piles))
    total_value = sum(sum(pile) for pile in piles)

    @cache
    def best_difference(taken):
        if taken == pile_sizes:
            return 0

        best = float('-inf')
        for pile_index, start in enumerate(taken):
            move_value = 0
            for end in range(start + 1, min(start + 3, pile_sizes[pile_index]) + 1):
                move_value += piles[pile_index][end - 1]
                next_taken = taken[:pile_index] + (end,) + taken[pile_index + 1:]
                difference = move_value - best_difference(next_taken)
                if difference > best:
                    best = difference

        return best

    difference = best_difference((0,) * len(piles))
    print((total_value + difference) // 2)


if __name__ == '__main__':
    main()
