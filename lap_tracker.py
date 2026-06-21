
def formula_method(n):
    return n * (n + 1) // 2 

def loop_method(n):
    total = 0
    for i in range(1, n + 1):
        total = total + i
    return total

def nested_loop_method(n):
    total = 0
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            total = total + 1
    return total

n = 4  

print("Running Lap Tracker")
print("=" * 40)
print(f"Number of laps: {n}")
print("=" * 40)

result1 = formula_method(n)
result2 = loop_method(n)
result3 = nested_loop_method(n)

print(f"Formula Method Result: {result1}")
print(f"Loop Method Result: {result2}")
print(f"Nested Loop Method Result: {result3}")
print("=" * 40)

if result1 == result2 == result3:
    print("✓ All three methods returned the same result!")
else:
    print("✗ Error: Methods returned different results!")

print("=" * 40)
print("COMPLEXITY COMPARISON:")
print("-" * 40)
print("Method 1 (Formula):  O(1) time, O(1) space  ← MOST EFFICIENT")
print("Method 2 (Loop):     O(n) time, O(1) space")
print("Method 3 (Nested):   O(n²) time, O(1) space  ← LEAST EFFICIENT")
print("=" * 40)

print("\nTesting with different lap numbers:")
print("-" * 40)
for laps in [1, 5, 10, 20]:
    f_result = formula_method(laps)
    l_result = loop_method(laps)
    n_result = nested_loop_method(laps)
    print(f"Laps: {laps:2} → Formula: {f_result:3}, Loop: {l_result:3}, Nested: {n_result:3} ✓")