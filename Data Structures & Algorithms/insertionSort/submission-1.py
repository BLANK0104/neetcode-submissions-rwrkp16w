from typing import List

class Pair:
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value

    def __repr__(self):
        return f"({self.key}, \"{self.value}\")"

class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        if not pairs:
            # If input is empty, return empty list as expected
            return []
        
        states = [[Pair(p.key, p.value) for p in pairs]]  # Initial state

        n = len(pairs)
        for i in range(1, n):
            current_pair = pairs[i]
            j = i - 1
            while j >= 0 and pairs[j].key > current_pair.key:
                pairs[j + 1] = pairs[j]
                j -= 1
            pairs[j + 1] = current_pair
            states.append([Pair(p.key, p.value) for p in pairs])
        
        return states
