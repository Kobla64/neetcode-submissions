class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for string in strs:
            result += f"{len(string)}#{string}"
        
        return result 

    def decode(self, s: str) -> List[str]:
        i = 0
        output = [] 

        while i < len(s):
            j = i 

            while s[j] != "#": #iterate until hashtag
                j += 1

            length = int(s[i:j]) #slice the length out

            word_start = j+1 #of course word begins shortly after hashtag
            word_end = length + word_start


            i = word_end #we continue from the end of the word -> ignore content

            output.append(s[word_start:word_end])
        return output

            
