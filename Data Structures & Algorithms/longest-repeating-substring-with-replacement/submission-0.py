class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mp = defaultdict(int) # count freq of certain char inside the window range
        l = 0
        res = 0
        maxf = 0
        for r in range(0, len(s)):
            mp[s[r]] += 1
            maxf = max(mp[s[r]], maxf)
            while (r - l + 1) - maxf > k:
                mp[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res