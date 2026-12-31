class Solution:

    def encode(self, strs: List[str]) -> str:

        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:

        res, i = [], 0

        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            res.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length
            
        return res

        # learnings
        # 1. this is a design problem with String Manipulation
        # 2. Understanding how to choose separators that won't conflict with input content(Delimiter Design/Collision)
        # 3. Using string lengths to unambiguously mark boundaries between encoded segments(Length-Prefix Encoding)
        # 4. nested while loops

        # Brush UP 
        # 1. while loop - no in-built pointer like for loop. create one and maintain its state inside the loop. This is the very advantage of while loop. while loop = Dynamic, conditional movement: Your next step (or whether you stop) depends on changing state, variable jumps, or convergence rules.
        # 2. for loop = Linear, predictable movement: You are stepping through a known sequence or range one unit at a time without altering the pace.
        # 3. In algorithms where outer loop progress is linear but inner loop adjustments are dynamic, combining both loops separates your invariants cleanly.





