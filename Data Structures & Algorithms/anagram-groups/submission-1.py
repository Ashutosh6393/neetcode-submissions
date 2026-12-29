class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        map = {}
        
        for i in strs: 

            newstr = "".join(sorted(i))

            map.setdefault(newstr, []).append(i)
        

        result = []
        
        for key, value in map.items():

            result.append(value)


        
        return result

