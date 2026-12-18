class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        minSpeed = 0

        while left <= right:
            speed = (left + right) // 2 # eating speed from a binary search
            timeToEat = 0
            for pile in piles:
                timeToEat += math.ceil(pile / speed)
            
            if timeToEat <= h:
                minSpeed = speed
                right = speed - 1
            else:
                left = speed + 1
        return minSpeed