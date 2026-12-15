from unicodedata import name


def greedy_change(amount, coins):
    if amount < 0:
        raise ValueError("Amount cannot be negative.")
    
    coins = sorted(coins, reverse=True)
    used_coins = []
    for coin in coins:
        while coin <= amount:
            used_coins.append(coin)
            amount -= coin
    return used_coins, amount

if name == "main":
    amount = 150
    coins = [25, 50, 100, 500, 1000, 2000]
    result, remaining = greedy_change(amount, coins)
    print("Coins Used:", result)
    print("Number of Coins:", len(result))
    print("Remaining Amount:", remaining)
    if remaining > 0:
        print("The remaining amount cannot be formed using available coins.")
    else:
        print("Exact change is available.")