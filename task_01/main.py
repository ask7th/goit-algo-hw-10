import time


coins = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(amount):
    result = {}

    for coin in coins:
        count = amount // coin
        if count > 0:
            result[coin] = count
            amount = amount % coin

    return result

def find_min_coins(amount):
    dp = [float('inf')] * (amount + 1)
    
    # обчислимо оптимум для всіх сум
    last_coin = [0] * (amount + 1)
    dp[0] = 0
    for current_sum in range(1, amount + 1):
        for coin in coins:
            if coin <= current_sum:
                if dp[current_sum - coin] + 1 < dp[current_sum]:
                    dp[current_sum] = dp[current_sum - coin] + 1
                    last_coin[current_sum] = coin

    # відновлюємо відповіді
    result = {}
    while amount > 0:
        coin = last_coin[amount]
        if coin in result:
            result[coin] += 1
        else:
            result[coin] = 1
        amount -= coin
        
    return result
    

amount = 113

# Жадібний алгоритм
start = time.perf_counter()
total_greedy = find_coins_greedy(amount)
end = time.perf_counter()

print("---Жадібний алгоритм---")
print(f"Решта з {amount}: {total_greedy}")
print("Greedy time:", end - start)

# Динамічне програмування
start = time.perf_counter()
total_min_coins = find_min_coins(amount)
end = time.perf_counter()

print("\n---Динамічне програмування---")
print(f"Решта з {amount}: {total_min_coins}")
print("DP time:", end - start)
