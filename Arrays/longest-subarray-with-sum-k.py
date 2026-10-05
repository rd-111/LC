class Solution:
    def maxSubarraySum(self, nums: list[int], a: int, b: int) -> int:
        n = len(nums)
        prefix = [0] * (n + 1)

        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        ans = float('-inf')

        for length in range(a, b + 1):
            current = prefix[length] - prefix[0]
            ans = max(ans, current)

            for i in range(length, n):
                current = prefix[i + 1] - prefix[i + 1 - length]
                ans = max(ans, current)

        return ans
