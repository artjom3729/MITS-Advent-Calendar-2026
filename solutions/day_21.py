from collections import defaultdict
from heapq import heappop, heappush
from pathlib import Path
from math import inf


def dijkstra(graph, start, limit=inf):
    distances = {start: 0}
    queue = [(0, start)]

    while queue:
        distance, vertex = heappop(queue)

        if distance != distances[vertex]:
            continue

        for neighbor, length in graph[vertex]:
            new_distance = distance + length

            if new_distance <= limit and new_distance < distances.get(neighbor, inf):
                distances[neighbor] = new_distance
                heappush(queue, (new_distance, neighbor))

    return distances


path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_21.txt'
lines = path.read_text(encoding='utf-8').splitlines()

capacity = int(lines[0].split(':')[1])
start = lines[1].split(':')[1].strip()
target = lines[2].split(':')[1].strip()
stations = set(lines[3].split(':')[1].split())

graph = defaultdict(list)

for line in lines[4:]:
    if line.strip():
        first, second, length = line.split()
        length = int(length)
        graph[first].append((second, length))
        graph[second].append((first, length))

stops = stations | {start, target}
reduced_graph = defaultdict(list)

for stop in stops - {target}:
    distances = dijkstra(graph, stop, capacity)

    for destination in stops - {stop}:
        if destination in distances:
            reduced_graph[stop].append((destination, distances[destination]))

print(dijkstra(reduced_graph, start)[target])
