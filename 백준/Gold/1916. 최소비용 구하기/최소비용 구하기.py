import heapq

N = int(input())
M = int(input())

INF = float('inf')
dist = [INF] * (N+1)

graph = [[] for _ in range(N+1)]
for _ in range(M):
    u, v, w = map(int, input().split())
    graph[u].append((v, w))

start, end = map(int, input().split())


def dijkstra(start):
    hq = []
    heapq.heappush(hq, (0, start))
    dist[start] = 0

    while hq:
        now_cost, now_node = heapq.heappop(hq)

        if dist[now_node] < now_cost:
            continue

        for next_node, weight in graph[now_node]:
            new_cost = now_cost + weight
            if new_cost < dist[next_node]:
                dist[next_node] = new_cost
                heapq.heappush(hq, (new_cost, next_node))

dijkstra(start)
print(dist[end])
