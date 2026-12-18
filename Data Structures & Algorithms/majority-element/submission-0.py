class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        seen = set()
        count=0
        nums = sorted(nums)
        for i in range(len(nums)):
            if nums[i] in seen:
                count+1;
        return nums[i]