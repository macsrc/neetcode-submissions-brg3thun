from typing import List

class Solution:
    def topKFrequent(self, numbers: List[int], k: int) -> List[int]:
        frequency_map = {}

        # Count frequency of each number
        for number in numbers:
            frequency_map[number] = 1 + frequency_map.get(number, 0)
        
        # Convert to list of [frequency, number]
        frequency_list = []
        for number, frequency in frequency_map.items():
            frequency_list.append([frequency, number])
        
        # Sort by frequency
        frequency_list.sort()

        # Get top k frequent elements
        top_k_elements = []
        while len(top_k_elements) < k:
            top_k_elements.append(frequency_list.pop()[1])            
        return top_k_elements