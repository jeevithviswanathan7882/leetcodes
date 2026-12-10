class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        l=[]
        f={}
        for i in nums:
            if i in f:
                f[i]+=1
            else:
                f[i]=0
        for k, j in f.items():
            if j>0:
                l.append(k)
        return l