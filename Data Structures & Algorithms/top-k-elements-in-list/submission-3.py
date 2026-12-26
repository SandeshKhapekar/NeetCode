class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        o = {}
        p = 0
        re = []
        for i in set(nums):
            o[i] = nums.count(i)
        sorted_desc = dict(sorted(o.items(), key=lambda item: item[1], reverse=True))
        while p < k:
            re.append(next(iter(sorted_desc)))
            del sorted_desc[next(iter(sorted_desc))]
            p = p + 1
        return re
