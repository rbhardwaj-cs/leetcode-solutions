# LeetCode 49 - Group Anagrams
# Difficulty: Medium
# Pattern: Hash Map + Sorting
# Time Complexity: O(n * k log k)
# Space Complexity: O(n * k)
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        seen = {}
        for i in range(len(strs)):
            key = "".join(sorted(strs[i]))
            
            if key not in seen:
                seen[key] = []
            
            seen[key].append(strs[i])
        
        return list(seen.values())
