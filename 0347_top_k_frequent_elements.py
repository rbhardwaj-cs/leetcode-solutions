# LeetCode 347 - Top K Frequent Elements
# Time: O(n + m log m) on average for n elements and m distinct values
# Space: O(m)

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        seen = {}
        for i in range(len(nums)):
            seen[nums[i]] = seen.get(nums[i], 0) + 1

        result = sorted(seen, key=seen.get, reverse=True)
        return result[:k]
