"""Compute shortest distances and predecessor links from a local LS database."""
import heapq
from math import inf

def dijkstra(graph, source):
    distances = dict.fromkeys(graph, inf)
    distances[source] = 0
    previous = {}
    queue = [(0, source)]
    while queue:
        cost, node = heapq.heappop(queue)
        if cost != distances[node]:
            continue
        for neighbor, weight in sorted(graph[node].items()):
            candidate = cost + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = node
                heapq.heappush(queue, (candidate, neighbor))
    return distances, previous

def reconstruct(previous, source, destination):
    path = [destination]
    while path[-1] != source:
        if path[-1] not in previous:
            return []
        path.append(previous[path[-1]])
    return path[::-1]
