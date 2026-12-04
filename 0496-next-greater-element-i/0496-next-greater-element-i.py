class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        d=[]
        for i in nums1:
            if i in nums2:
                o=nums2.index(i)
                e=nums2[o+1:]
                if len(e)==0:
                   d.append(-1)
                else:
                    for j in e:
                        if j>i:
                            d.append(j)
                            break
                    else:
                        d.append(-1)
        return d