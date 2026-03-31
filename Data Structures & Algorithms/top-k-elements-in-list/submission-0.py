class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        # Phase 1: Build the Hash Map (Dictionary)
        count_map = {}
        for num in nums:
            # If the number exists in the map, add 1. If not, default to 0 and add 1.
            count_map[num] = count_map.get(num, 0) + 1
            
        # Phase 2: Sort the Keys (the numbers) based on their Values (the frequencies)
        # We use reverse=True so the highest frequencies are at the front of the list
        sorted_nums = sorted(count_map.keys(), key=lambda x: count_map[x], reverse=True)
        
        # Phase 3: Return only the top 'k' elements
        return sorted_nums[:k]