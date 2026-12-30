class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        unique = [i for i in arr if arr.count(i) == 1]
        if k > len(unique):
            return ""
        return unique[k-1]

        