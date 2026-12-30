class Solution:
    def kthDistinct(self, arr, k):
        for value in arr:
            if arr.count(value) == 1:
                k -= 1
                if k == 0:
                    return value
        return ""
