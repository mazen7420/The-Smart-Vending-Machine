from DP_change import dp_change
from greedy import greedy_change

def can_make_change(amount, coin_stock):

    reachable = {0}

    for coin, stock in coin_stock.items():

        for _ in range(stock):

            new_reachable = set(reachable)

            for current in reachable:

                new_amount = current + coin

                if new_amount <= amount:
                    new_reachable.add(new_amount)

            reachable = new_reachable

    return amount in reachable

def validate_greedy(amount, coins, remaining, coin_values):

    valid_denominations = all(
        coin in coin_values for coin in coins
    )

    correct_sum = sum(coins) + remaining == amount

    return valid_denominations and correct_sum


def validate_dp(amount, result, solutions, coin_stock):

    if result is None:
        return solutions[amount] is None, []

    used_coins = solutions[amount]

    if used_coins is None:
        return False, []

    correct_sum = sum(used_coins) == amount
    correct_count = len(used_coins) == result

    stock_valid = all(
        used_coins.count(coin) <= stock
        for coin, stock in coin_stock.items()
    )

    valid_denominations = all(
        coin in coin_stock for coin in used_coins
    )

    return (
        correct_sum
        and correct_count
        and stock_valid
        and valid_denominations
    ), used_coins

def run_test(name, amount, coin_values, coin_stock,
             expected_greedy_count, expected_remaining, expected_dp):

    print(f"\n--- {name} ---")
    print("Amount:", amount)

    # Greedy Testing
    if expected_greedy_count is not None:

        greedy_coins, remaining = greedy_change(
            amount, coin_values.copy()
        )

        greedy_valid = validate_greedy(
            amount, greedy_coins, remaining, coin_values
        )

        greedy_pass = (
            len(greedy_coins) == expected_greedy_count
            and remaining == expected_remaining
            and greedy_valid
        )

        print("Greedy:", greedy_coins)
        print("Greedy Count:", len(greedy_coins))
        print("Remaining Amount:", remaining)
        print("Greedy Validation:", "PASS" if greedy_valid else "FAIL")
        print("Greedy Test:", "PASS" if greedy_pass else "FAIL")

    else:
        print("Greedy Test: N/A (Not applicable)")

    # Dynamic Programming Testing
    dp_result, dp_table, solutions = dp_change(
        amount, coin_stock.copy()
    )

    if dp_result is not None:

        dp_valid, dp_coins = validate_dp(
            amount, dp_result, solutions, coin_stock
        )

    else:
     dp_valid = (
        expected_dp is None
        and not can_make_change(amount, coin_stock)
     )
     dp_coins = []

    dp_pass = (
        dp_result == expected_dp
        and dp_valid
    )

    print("DP Minimum:", dp_result)
    print("DP Reconstructed Coins:", dp_coins)
    print("DP Validation:", "PASS" if dp_valid else "FAIL")
    print("DP Test:", "PASS" if dp_pass else "FAIL")


if __name__ == "__main__":

    run_test(
        "TC01 - Default Coin System",
        275,
        [25, 50, 100, 500, 1000, 2000],
        {25: 5, 50: 5, 100: 5, 500: 5, 1000: 5, 2000: 5},
        4, 0, 4
    )

    run_test(
        "TC02 - Greedy Counterexample",
        6,
        [1, 3, 4],
        {1: 5, 3: 5, 4: 5},
        3, 0, 2
    )

    run_test(
        "TC03 - Zero Amount",
        0,
        [1, 3, 4],
        {1: 5, 3: 5, 4: 5},
        0, 0, 0
    )

    run_test(
        "TC04 - Impossible Amount",
        2,
        [3, 4],
        {3: 5, 4: 5},
        0, 2, None
    )

    run_test(
        "TC05 - Limited Coin Supply",
        12,
        [1, 3, 4, 6],
        {1: 1, 3: 1, 4: 2, 6: 1},
        None, None, 4
    )
    run_test(
        "TC06 - Exact Single Coin",
        100,
        [25, 50, 100],
        {25: 5, 50: 5, 100: 5},
        1, 0, 1
    )

    run_test(
        "TC07 - Multiple Coin Combination",
        75,
        [25, 50],
        {25: 3, 50: 1},
        2, 0, 2
    )