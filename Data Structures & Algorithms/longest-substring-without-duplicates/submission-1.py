class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        l,r = 0,1 

        max_longest = 1

        while r < len(s): 

            if s[r] not in s[l:r]: #case: different 

                max_longest = max(max_longest, r - l + 1)

                r += 1

            
            else: #case have duplicates: -> start with new substring     
                l += 1
        
        return max_longest 
     