from heapq import heapify, heappop, heappush
from pathlib import Path

input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_12.txt'

with input_path.open(encoding='utf-8') as input_file:
    target = input_file.readline().split(':', 1)[1].strip()
    dependencies = {}
    for line in input_file:
        program, requirements = line.split(':', 1)
        requirements = requirements.strip()
        dependencies[program] = [] if requirements == '-' else requirements.split()

needed = {target}
pending = [target]
while pending:
    program = pending.pop()
    for requirement in dependencies[program]:
        if requirement not in needed:
            needed.add(requirement)
            pending.append(requirement)

dependents = {program: [] for program in needed}
remaining = {}
for program in needed:
    remaining[program] = len(dependencies[program])
    for requirement in dependencies[program]:
        dependents[requirement].append(program)

ready = [program for program in needed if remaining[program] == 0]
heapify(ready)

order = []
while ready:
    program = heappop(ready)
    order.append(program)
    for dependent in dependents[program]:
        remaining[dependent] -= 1
        if remaining[dependent] == 0:
            heappush(ready, dependent)

if len(order) == len(needed):
    print(' '.join(order))
else:
    print('VÕIMATU')
