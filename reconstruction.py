from DP_change import dp_change
from greedy import greedy_change

def reconstruct(amount, solutions):
    return solutions[amount]

def counterexample(amount, coins):
    greedy_coins, left = greedy_change(amount, list(coins))
    best, dp, last = dp_change(amount, coins)
    if best is None:
        print("This amount cannot be made with these coins")
        return
    dp_coins = reconstruct(amount, last)

    print("Coins:", list(coins), "| Amount:", amount)
    print("Greedy:", greedy_coins, "->", len(greedy_coins), "coins")
    print("DP:", dp_coins, "->", len(dp_coins), "coins")
    
    greedy_valid = (
    sum(greedy_coins) == amount
    and all(
        greedy_coins.count(coin) <= stock
        for coin, stock in coins.items()
    )
)

    if not greedy_valid:
     print("Greedy failed, it produced invalid change due to limited stock")

    elif len(greedy_coins) > len(dp_coins):
     print("Greedy failed, it used more coins than DP")

    else:
     print("Both gave the same number of coins")

if __name__ == "__main__":
    counterexample(275, {25: 5, 50: 5, 100: 5, 500: 5, 1000: 5, 2000: 5})
    print()
    counterexample(6, {1: 5, 3: 5, 4: 5})
    counterexample(0, {1: 5, 3: 5, 4: 5})
    counterexample(2, {3: 5, 4: 5})
    counterexample(12, {1: 1, 3: 1, 4: 2, 6: 1})

