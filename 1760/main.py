

ts = int(input())




for i in range(ts):
    nums = list(map(int, input().split()))
    mi = min(nums)
    mx = max(nums)
    for j in nums:

        if j != mi and j != mx:
            print(j)

