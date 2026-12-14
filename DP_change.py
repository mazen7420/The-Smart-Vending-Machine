INF = float("inf")


def dp_change(amount, coins, visualize=False):

    if amount < 0:
        return None, [], []

    # Expand limited stock into individual coins
    coin_list = []

    for coin, stock in coins.items():
        coin_list.extend([coin] * stock)

    # DP table
    dp = [INF] * (amount + 1)
    dp[0] = 0

    # Store the actual coins used for each amount
    solutions = [None] * (amount + 1)
    solutions[0] = []

    # Process each physical coin only once
    for coin in coin_list:

        for r in range(amount, coin - 1, -1):

            if dp[r - coin] != INF:

                coins_needed = dp[r - coin] + 1

                if coins_needed < dp[r]:

                    dp[r] = coins_needed

                    solutions[r] = solutions[r - coin] + [coin]

    if visualize:

        print("\n--- DP Table Visualization ---")

        for r in range(amount + 1):

            print(
                f"Amount: {r:3} | "
                f"Minimum Coins: {dp[r]} | "
                f"Coins: {solutions[r]}"
            )

    if dp[amount] == INF:

        print("exact change only")
        return None, dp, solutions

    return dp[amount], dp, solutions


if __name__ == "__main__":

    amount = 12

    coins = {
        1: 1,
        3: 1,
        4: 2,
        6: 1
    }

    min_coins, dp_table, solutions = dp_change(
        amount, coins, visualize=True
    )

    print("\nAmount:", amount)
    print("Minimum coins needed:", min_coins)
    print("Coins used:", solutions[amount])