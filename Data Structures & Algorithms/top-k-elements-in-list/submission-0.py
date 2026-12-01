class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        frequencies = {} 

        for num in nums: 
            frequencies[num] = frequencies.get(num, 0) + 1
        
        sorted_frequency = sorted(frequencies.items(), key=lambda item: item[1], reverse=True)
        

        result = []
        for i in range(k): 
            result.append(sorted_frequency[i][0])
        
        return result


        
        
        

        