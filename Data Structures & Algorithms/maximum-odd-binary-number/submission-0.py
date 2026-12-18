class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        countOne = 0
        for char in s:
            if char == "1":
                countOne += 1
        return "1" * (countOne - 1) + "0" * (len(s) - countOne) + "1"