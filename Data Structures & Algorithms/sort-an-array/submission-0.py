import bisect
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        ordered = []
        for num in nums:
            bisect.insort(ordered, num)
        return ordered