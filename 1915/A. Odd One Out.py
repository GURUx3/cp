ts = int(input())

for _ in range(ts):
    nums = sorted(map(int, input().split()))

    if nums[0] == nums[1]:
        print(nums[2])
    else:
        print(nums[0])