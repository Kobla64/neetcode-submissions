class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hashmap = {} 

        for index , num in enumerate(nums):
            subtraction = target - num

            if subtraction in hashmap.keys():
                return [hashmap[subtraction], index] 
                
            hashmap[num] = index 