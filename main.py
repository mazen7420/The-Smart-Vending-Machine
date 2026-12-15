
import time

from DP_change import dp_change
from greedy import greedy_change

# 1. Performance test amounts
test_amounts = [275, 500, 1000, 2000, 5000, 10000]

# Store performance results
performance_results = []

# 2. Input Validation
while True:
    try:
        amount = int(input("Enter the amount in piastres: "))

        if amount < 0:
            print("Invalid input! Amount cannot be negative.")
        else:
            break

    except ValueError:
        print("Invalid input! Please enter a valid integer.")

# 3. Available Coin Stock
coin_stock = {
    25: 5,
    50: 5,
    100: 5,
    500: 5,
    1000: 5,
    2000: 5
}

coin_values = list(coin_stock.keys())

# 4. Run Greedy Algorithm
start_time = time.perf_counter()

greedy_coins, greedy_remaining = greedy_change(
    amount, coin_values
)

greedy_time = time.perf_counter() - start_time

# 5. Run Dynamic Programming
start_time = time.perf_counter()

dp_result, dp_table, solutions = dp_change(
    amount, coin_stock
)

dp_time = time.perf_counter() - start_time

# 6. Display Algorithm Results
print("\n===== Greedy Algorithm =====")
print("Coins Used:", greedy_coins)
print("Number of Coins:", len(greedy_coins))
print("Remaining Amount:", greedy_remaining)
print("Execution Time:", greedy_time, "seconds")

print("\n===== Dynamic Programming =====")

if dp_result is not None:
    print("Coins Used:", solutions[amount])
    print("Minimum Number of Coins:", dp_result)
    print("Execution Time:", dp_time, "seconds")
else:
    print("Exact change only - No solution available.")

# 7. Run Performance Tests
for test_amount in test_amounts:

    # Measure Greedy
    start_time = time.perf_counter()

    greedy_test_coins, greedy_test_remaining = greedy_change(
        test_amount, coin_values.copy()
    )

    greedy_test_time = time.perf_counter() - start_time

    # Measure DP
    start_time = time.perf_counter()

    dp_test_result, dp_test_table, dp_test_solutions = dp_change(
        test_amount, coin_stock.copy()
    )

    dp_test_time = time.perf_counter() - start_time

    performance_results.append((
        test_amount,
        greedy_test_time,
        dp_test_time
    ))

# 8. Display Performance Comparison
print("\n===== Performance Comparison =====")

print(f"{'Amount':<12}{'Greedy Time':<20}{'DP Time':<20}")

for result in performance_results:
    print(
        f"{result[0]:<12}"
        f"{result[1]:<20.10f}"
        f"{result[2]:<20.10f}"
    )

# 9. Greedy Counterexample Test
print("\n===== Greedy Counterexample Test =====")

counterexample_amount = 6
counterexample_coins = [1, 3, 4]

counterexample_stock = {
    1: 5,
    3: 5,
    4: 5
}

greedy_counterexample, greedy_remaining = greedy_change(
    counterexample_amount,
    counterexample_coins.copy()
)

dp_counterexample, dp_table, dp_solutions = dp_change(
    counterexample_amount,
    counterexample_stock.copy()
)

print("Amount:", counterexample_amount)
print("Greedy Coins:", greedy_counterexample)
print("Greedy Count:", len(greedy_counterexample))
print("DP Coins:", dp_solutions[counterexample_amount])
print("DP Minimum Count:", dp_counterexample)
