class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        N = len(flowerbed)
        for i in range(N):
            if n <= 0:
                return True
            if flowerbed[i] == 0:
                if i - 1 >= 0 and flowerbed[i-1] == 1:
                    continue
                if i + 1 < N and flowerbed[i+1] == 1:
                    continue
                flowerbed[i] = 1
                n -= 1
        return n <= 0
