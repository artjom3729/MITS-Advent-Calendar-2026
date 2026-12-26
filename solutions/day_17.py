from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_17.txt'

with input_path.open(encoding='utf-8') as file:
    player_count = int(file.readline().split()[-1])
    probability = int(file.readline().split()[-1].rstrip('%')) / 100
    losses = [[] for _ in range(player_count)]

    for line in file:
        winner, loser = map(int, line.split())
        losses[loser - 1].append(winner - 1)

ranks = [1 / player_count] * player_count

while True:
    undefeated_rank = sum(rank for rank, opponents in zip(ranks, losses) if not opponents)
    base_rank = (1 - probability + probability * undefeated_rank) / player_count
    new_ranks = [base_rank] * player_count

    for rank, opponents in zip(ranks, losses):
        if opponents:
            share = probability * rank / len(opponents)
            for opponent in opponents:
                new_ranks[opponent] += share

    if probability == 1:
        new_ranks = [(old + new) / 2 for old, new in zip(ranks, new_ranks)]

    difference = sum(abs(old - new) for old, new in zip(ranks, new_ranks))
    ranks = new_ranks

    if difference < 1e-12:
        break

print(ranks.index(max(ranks)) + 1)
