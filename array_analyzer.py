import numpy as np

n = int(input())
values = list(map(int, input().split()))

arr = np.array(values)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean:", f"{np.mean(arr):.2f}")
print("Elements at indices 1, 3, 5, ...:", arr[1::2])
print("After adding 5:", arr + 5)
