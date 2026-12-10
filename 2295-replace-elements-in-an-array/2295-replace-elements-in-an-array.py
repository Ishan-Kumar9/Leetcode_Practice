class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        dic = {value: index for index, value in enumerate(nums)}
        for old, new in operations:
            idx = dic[old]

            nums[idx] = new
            dic[new] = idx
            del dic[old]

        return nums