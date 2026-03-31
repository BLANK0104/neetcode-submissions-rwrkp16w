from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        # 1. Setting up our empty bins
        anagram_map = defaultdict(list)
        
        # 2. Looking at each word one by one
        for word in strs:
            
            # 3. Creating the sticky note label
            signature = "".join(sorted(word))
            
            # 4. Dropping the word into the correct bin
            anagram_map[signature].append(word)
            
        # 5. Gathering all the bins to return
        return list(anagram_map.values())