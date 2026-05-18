import heapq

def min_cost_to_connect_cables(cables):
    if not cables:
        return 0

    heapq.heapify(cables)
    total_cost = 0

    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)
        current_cost = first + second
        total_cost += current_cost
        heapq.heappush(cables, current_cost)

    return total_cost


cables = [8, 4, 6, 12]
print(min_cost_to_connect_cables(cables))