class Solution:
    def encode(self, strs: List[str]) -> str:
        s = ""

        for itm in strs:
            s += str(len(itm)) + "#" + itm
        return s

    def decode(self, s: str) -> List[str]:
        i = 0
        ans = []
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            ans.append(s[i:j])
            i = j
        return ans
