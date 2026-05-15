nums = list(map(int, input().split()))
length = len(nums)
result = set()
nums.sort()

for i in range(length - 2):
    seen = {nums[i + 1]}

    for j in range(i + 1, length):
        complement = -nums[i] - nums[j]

        if complement in seen:
            item = sorted([nums[i], complement, nums[j]])
            result.add(tuple(item))

        seen.add(nums[j])

print([list(item) for item in result])
