from pathlib import Path

sizes = {}
references = {}
roots = []

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_20.txt'

with input_path.open(encoding='utf-8') as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        if line.endswith(':'):
            section = line
            continue

        first, second = line.split()

        if section == 'objektid:':
            object_id = int(first)
            sizes[object_id] = int(second)
            references[object_id] = []
        elif section == 'viited:':
            references[int(first)].append(int(second))
        elif section == 'muutujad:':
            roots.append(int(second))

reachable = set(roots)
stack = list(reachable)

while stack:
    object_id = stack.pop()

    for target in references[object_id]:
        if target not in reachable:
            reachable.add(target)
            stack.append(target)

print(sum(size for object_id, size in sizes.items() if object_id not in reachable))
