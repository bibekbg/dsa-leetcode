class Solution:
    def secondHighest(self, s: str) -> int:
        nun = sorted(set(int(i) for i in s if i.isdigit()))
        return nun[-2] if len(nun) >= 2 else -1