class Solution:
    def stoneGame(self, piles: list[int]) -> bool:
        if len(piles)%2==0:
            return True
        else:
            return False