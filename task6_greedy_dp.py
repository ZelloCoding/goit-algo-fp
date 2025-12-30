def greedy_algorithm(items, budget):
    sorted_items = sorted(items.items(), key=lambda x: x[1]['calories']/x[1]['cost'], reverse=True)
    total_calories = 0
    total_cost = 0
    chosen = []
    for item, data in sorted_items:
        if total_cost + data['cost'] <= budget:
            chosen.append(item)
            total_cost += data['cost']
            total_calories += data['calories']
    return chosen, total_cost, total_calories

def dynamic_programming(items, budget):
    n = len(items)
    item_list = list(items.items())
    dp = [[0]*(budget+1) for _ in range(n+1)]

    for i in range(1, n+1):
        name, data = item_list[i-1]
        for w in range(budget+1):
            if data['cost'] <= w:
                dp[i][w] = max(dp[i-1][w], dp[i-1][w - data['cost']] + data['calories'])
            else:
                dp[i][w] = dp[i-1][w]

    w = budget
    chosen = []
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            name, data = item_list[i-1]
            chosen.append(name)
            w -= data['cost']

    total_cost = sum(items[item]['cost'] for item in chosen)
    total_calories = sum(items[item]['calories'] for item in chosen)
    return chosen, total_cost, total_calories
