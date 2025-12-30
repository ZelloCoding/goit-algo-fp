# task3_dijkstra.py
import heapq

class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, w):
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:  # додати цільову вершину
            self.graph[v] = []
        self.graph[u].append((v, w))

    def dijkstra(self, start):
        heap = [(0, start)]
        distances = {vertex: float('inf') for vertex in self.graph}
        distances[start] = 0
        while heap:
            current_dist, current_vertex = heapq.heappop(heap)
            if current_dist > distances[current_vertex]:
                continue
            for neighbor, weight in self.graph.get(current_vertex, []):
                distance = current_dist + weight
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(heap, (distance, neighbor))
        return distances