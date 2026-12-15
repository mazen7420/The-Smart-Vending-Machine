INF = float("inf")

def expand_coin_stock(coins):
    coin_list = []
    for coin, stock in coins.items():
        coin_list.extend([coin] * stock)
    return coin_list


def visualize_dp_table(dp, solutions):
    print("\n--- DP Table Visualization ---")
    print(f"{'r':>3} | {'dp[r]':>6} | {'coins_used[r]'}")
    print("-" * 40)
    for r in range(len(dp)):
        dp_val = str(dp[r])
        used_val = str(solutions[r])
        print(f"{r:>3} | {dp_val:>6} | {used_val}")
    print("-" * 40 + "\n")


def dp_change(amount, coins, visualize=False):
    if amount < 0:
        return None, [], []

    coin_list = expand_coin_stock(coins)

    dp = [INF] * (amount + 1)
    dp[0] = 0

    solutions = [None] * (amount + 1)
    solutions[0] = []

    for coin in coin_list:
        for r in range(amount, coin - 1, -1):
            if dp[r - coin] != INF:
                coins_needed = dp[r - coin] + 1
                if coins_needed < dp[r]:
                    dp[r] = coins_needed
                    solutions[r] = solutions[r - coin] + [coin]

    if visualize:
        visualize_dp_table(dp, solutions)

    if dp[amount] == INF:
        print("exact change only")
        return None, dp, solutions

    return dp[amount], dp, solutions


if __name__ == "__main__":
    amount = 12
    coins = {1: 1, 3: 1, 4: 2, 6: 1}
    min_coins, dp_table, solutions = dp_change(amount, coins, visualize=True)
    print("Amount:", amount)
    print("Minimum coins needed:", min_coins)
    print("Coins used:", solutions[amount])
