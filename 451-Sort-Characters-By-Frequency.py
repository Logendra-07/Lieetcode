from collections import Counter

class Solution:
    def frequencySort(self, s: str) -> str:
        counts = Counter(s)
        
        result = []
        for char, freq in counts.most_common():
            result.append(char * freq)
            
        return "".join(result)