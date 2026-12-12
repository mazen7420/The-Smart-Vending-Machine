from DP_change import dp_change
from greedy import greedy_change

def reconstruct(amount, last_coin_used):
    coins = []
    while amount > 0:
        coins.append(last_coin_used[amount])
        amount -= last_coin_used[amount]
    return coins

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
    
    if len(greedy_coins) > len(dp_coins):
        print("Greedy failed, it used more coins than DP")
    else:
        print("Both gave the same number of coins")

if __name__ == "__main__":
    counterexample(275, {25: 5, 50: 5, 100: 5, 500: 5, 1000: 5, 2000: 5})
    print()
    counterexample(6, {1: 5, 3: 5, 4: 5})
