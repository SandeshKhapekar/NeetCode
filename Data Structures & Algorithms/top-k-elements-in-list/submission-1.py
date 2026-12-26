class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        return sorted(set(nums), key=nums.count, reverse=True)[:k]
