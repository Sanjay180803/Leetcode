class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        need = {}
        window = {}

        for ch in t:
            need[ch] = need.get(ch, 0) + 1

        have = 0
        required = len(need)

        i = 0
        best_start = 0
        best_length = float("inf")

        for j in range(len(s)):
            ch = s[j]
            window[ch] = window.get(ch, 0) + 1

            if ch in need and window[ch] == need[ch]:
                have += 1

            while have == required:
                length = j - i + 1

                if length < best_length:
                    best_start = i
                    best_length = length

                left = s[i]
                window[left] -= 1

                if left in need and window[left] < need[left]:
                    have -= 1

                i += 1

        if best_length == float("inf"):
            return ""

        return s[best_start:best_start + best_length]
        