class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        result = defaultdict(list) 

        for string in strs:

            s = sorted(string)

            result[tuple(s)].append(string) #hashmap has the form (1,...,1,...,1) -> [eat,ate,...]

        return list(result.values())


        