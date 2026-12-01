class Solution:
    def isPalindrome(self, s: str) -> bool:
        #joining, filtering, lowercasing
        cleaned_string = "".join([char for char in s if char.isalnum()]).lower()
    
        return cleaned_string == cleaned_string[::-1]
            
        