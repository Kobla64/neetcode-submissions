class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        result = defaultdict(list) 

        for string in strs:

            count = [0] * 26 #a...z

            for char in string:
                count[ord(char) - ord("a")] += 1 #increase count for each element 
            
            result[tuple(count)].append(string) #hashmap has the form (1,...,1,...,1) -> [eat,ate,...]

        return list(result.values())


        