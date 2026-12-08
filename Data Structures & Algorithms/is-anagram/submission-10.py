class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        # input shape : arrays
        # input properties/ask : membership and frequency 
        # brute force : comparing each char from s to each char in t -> O(n^2)
        # size constraints : min one char is present, max is high
        # value constraints : small english letters -> 26
        # potential strategies : hashmap, hashset, freq map  with O(n) complexity; no order or positioning invovled

        # count of each word matters as well
        if len(s) != len(t):
            return False

        hash_map_s, hash_map_t = {}, {}

        for i in range(len(s)):
            hash_map_s[s[i]] = 1 + hash_map_s.get(s[i], 0)
            hash_map_t[t[i]] = 1 + hash_map_t.get(t[i], 0)

        return hash_map_s == hash_map_t

        # learnings:
        # anagram is not pallindrome(spelled same from left/right). 
        # Prev ideas used : "contains duplicate" problem
        