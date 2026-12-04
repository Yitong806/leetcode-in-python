from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        left = 0
        right = 0
        target = Counter(t)
        current_windows = Counter()
        fit = 0
        ans_length, ans_left, ans_right = 1e9, 0, 0
        while right < len(s):
            r = s[right]
            right += 1
            if r in target:
                current_windows[r] += 1
                if current_windows[r] == target[r]:
                    fit += 1

            while fit == len(target):
                if ans_length > right - left:
                    ans_length = right - left
                    ans_left = left
                    ans_right = right
                l = s[left]
                left += 1
                if l in target:
                    if current_windows[l] == target[l]:
                        fit -= 1
                    current_windows[l] -= 1


        return s[ans_left: ans_right]
