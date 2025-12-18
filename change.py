import time

def find_coins_greedy(amount, coins=[50, 25, 10, 5, 2, 1]):
    """
    Greedy algorithm to find the number of coins for a given amount.
    """
    result = {}
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            amount %= coin
            result[coin] = count
    return result

def find_min_coins(amount, coins=[50, 25, 10, 5, 2, 1]):
    """
    Dynamic programming algorithm to find the minimum number of coins.
    """
    # Initialize DP table with infinity
    # dp[i] will store the minimum coins needed for amount i
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    # Track which coin was used to get the minimum for each amount
    coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin

    # If no solution found
    if dp[amount] == float('inf'):
        return {}

    # Reconstruct the result dictionary
    result = {}
    current_amount = amount
    while current_amount > 0:
        coin = coin_used[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin

    return result

# --- Testing and Performance Comparison ---
if __name__ == "__main__":
    test_amount = 113
    print(f"Testing amount: {test_amount}")
    print(f"Greedy Result: {find_coins_greedy(test_amount)}")
    print(f"DP Result:     {find_min_coins(test_amount)}")

    # Performance test for a large amount
    large_amount = 50000
    
    start_time = time.time()
    find_coins_greedy(large_amount)
    print(f"\nGreedy Time for {large_amount}: {time.time() - start_time:.6f} seconds")
    
    start_time = time.time()
    find_min_coins(large_amount)
    print(f"DP Time for {large_amount}:     {time.time() - start_time:.6f} seconds")