class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        if not s or not words:
            return []
        word_len = len(words[0])
        num_words = len(words)
        total_len = word_len * num_words
        target = sorted(words)
        total = []
        for i in range(len(s) - total_len + 1):
            window = s[i : i + total_len]
            chunks = []
            for j in range(0, total_len, word_len):
                chunks.append(window[j : j + word_len])
            if sorted(chunks) == target:
                total.append(i)
                
        return total
