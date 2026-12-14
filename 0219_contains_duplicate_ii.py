# LeetCode 219 - Contains Duplicate II
# Difficulty: Easy
# Pattern: Hash Map
# Time Complexity: O(n) average
# Space Complexity: O(n)
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        seen = {}

        for i in range(len(nums)):
            if nums[i] in seen:
                distance = i - seen[nums[i]]

                if distance <= k:
                    return True
            seen[nums[i]] = i

        return False
        
