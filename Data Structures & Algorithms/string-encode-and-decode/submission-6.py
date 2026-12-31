class Solution:

    def encode(self, strs: List[str]) -> str:

        res = []
        for s in strs:
            l = len(s)
            enc_s = f"{l}#{s}"
            res.append(enc_s)
        return ''.join(res)

    def decode(self, s: str) -> List[str]:

        res = []
        idx = 0
        string = ""
        str_length = ""
        print(s)

        while(idx < len(s)):
            
            if s[idx] == "#":
                str_length = int(str_length)
                string = s[idx + 1 : idx + str_length + 1]
                res.append(string)
                idx += str_length
                str_length = ""
                # print(string)
                # print(idx)
            else:
                str_length += s[idx]
            idx+=1
        return res