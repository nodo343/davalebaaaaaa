from concurrent.futures import ThreadPoolExecutor
from functools import reduce

def is_prime(num):
    """Check if a number is prime"""
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    for i in range(3, int(num**0.5) + 1, 2):
        if num % i == 0:
            return False
    return True

def check_primes_parallel(num_list):
    """Check if numbers are prime using parallel processing"""
    with ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(is_prime, num_list))
    return results

# Test with the given list
num_list = [17, 25, 74, 199, 101, 41, 39, 50, 20, 19, 51]
results = check_primes_parallel(num_list)

# Display results
for num, is_prime_result in zip(num_list, results):
    print(f"{num}: {'მარტივი' if is_prime_result else 'არა მარტივი'}")

# Summary
prime_count = sum(results)
print(f"\nმარტივი რიცხვების რაოდენობა: {prime_count}")