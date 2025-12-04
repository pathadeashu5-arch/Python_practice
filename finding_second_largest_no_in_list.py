nums = [10, 20, 103, 45, 99]

First_small = float("-infinity")
print(First_small)
for i in nums:
    if i > First_small:
        First_small = i
second_small = float("-infinity")
for i in nums:
    if i>second_small and i<First_small:
        second_small = i
print(second_small)