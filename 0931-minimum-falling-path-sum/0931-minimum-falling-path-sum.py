class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n=len(matrix)
        for r in range(1,n):
            for c in range(n):
                mid=matrix[r-1][c]
                lft=matrix[r-1][c-1] if c>0 else float("inf")
                rgt=matrix[r-1][c+1] if c<n-1 else float("inf")
                matrix[r][c]=matrix[r][c]+min(mid,lft,rgt)
        return min(matrix[-1])