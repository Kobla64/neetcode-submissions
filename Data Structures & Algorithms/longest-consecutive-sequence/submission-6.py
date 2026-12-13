class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if nums == []:
            return 0
    

        nums = sorted(set(nums)) #this should be illegal
        counter = 1
        max_counter = 1

        for i in range(1,len(nums)):
            if nums[i-1] + 1  != nums[i]:
                counter =  1
                continue 
            
            counter +=1 
            max_counter = max(max_counter, counter)

        return max_counter 
        