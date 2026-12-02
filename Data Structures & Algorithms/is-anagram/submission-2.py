class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        hashs = dict()
        hasht = dict()
        for char in s:
            if char in hashs:
                hashs[char] += 1
            else:
                hashs[char] = 1

        for char in t:
            if char in hasht:
                hasht[char] += 1
            else:
                hasht[char] = 1
        
        if hashs == hasht:
            return True
        else:
            return False

         
        