class Solution:
    def kthDistinct(self, arr, k):
        c= Counter(arr)
        for i in arr:
            if c[i] == 1:
                k -= 1
                if k == 0:
                    return i
        return ""
