class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        mpp = {}

        for i in range(len(nums)):
            mpp[nums[i]] = mpp.get(nums[i], 0) + 1

        for key, value in mpp.items():
            if value == 1:
                return key
