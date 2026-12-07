class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        nums = [1] + nums + [1]
        n = len(nums)
        dp = [[0] * n for _ in range(n)]

        for length in range(1, n - 1):          # interval length
            for l in range(1, n - length):
                r = l + length - 1
                left = nums[l - 1]              # hoist out of inner loop
                right = nums[r + 1]
                best = 0
                dp_l = dp[l]                    # local alias
                for i in range(l, r + 1):
                    coins = left * nums[i] * right + dp_l[i - 1] + dp[i + 1][r]
                    if coins > best:            # faster than max(...)
                        best = coins
                dp_l[r] = best

        return dp[1][n - 2]