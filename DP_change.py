INF = float("inf")

def visualize_dp_table(dp, last_coin_used, coins_count_used):
    print("\n--- DP Table Visualization ---")
    print(f"{'r':>3} | {'dp[r]':>6} | {'last_coin':>9} | {'coins_count_used[r]'}")
    print("-" * 55)
    for r in range(len(dp)):
        dp_val = str(dp[r])
        last_val = str(last_coin_used[r])
        used_val = str(coins_count_used[r])
        print(f"{r:>3} | {dp_val:>6} | {last_val:>9} | {used_val}")
    print("-" * 55 + "\n")


def dp_change(amount, coins, visualize=False):
    if amount < 0:
        return None, [], []

    dp = [INF] * (amount + 1)
    dp[0] = 0

    last_coin_used = [None] * (amount + 1)

    coins_count_used = [{} for _ in range(amount + 1)]

    for r in range(1, amount + 1):

        for coin, stock in coins.items():

            if coin > r:
                continue

            already_used = coins_count_used[r - coin].get(coin, 0)

            if dp[r - coin] != INF and already_used < stock:
                coins_needed = 1 + dp[r - coin]
                if coins_needed < dp[r]:
                    dp[r] = coins_needed
                    last_coin_used[r] = coin
                    coins_count_used[r] = coins_count_used[r - coin].copy()
                    coins_count_used[r][coin] = already_used + 1

    if visualize:
        visualize_dp_table(dp, last_coin_used, coins_count_used)

    if dp[amount] == INF:
        print("exact change only")
        return None, dp, last_coin_used

    return dp[amount], dp, last_coin_used




if __name__ == "__main__":
    amount = 150
    coins = {25: 2, 50: 1, 100: 1, 500: 2, 1000: 1, 2000: 1}
    min_coins, dp_table, last_coin_used_table = dp_change(amount, coins, visualize=True)
    print("Amount:", amount)
    print("Minimum coins needed:", min_coins)