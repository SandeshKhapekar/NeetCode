class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        nums= sorted(nums)
        result = len(nums)//2
        return nums[result]