# 0076. Minimum Window Substring

## Problem

Given two strings `s` and `t`, return the **minimum window substring** of `s` such that every character in `t` (including duplicates) is included in the window. If there is no such substring, return an empty string `""`.

---

## Approach: Sliding Window with Hash Map Frequency Tracking

### Intuition

We need to find the shortest contiguous segment in `s` that contains all characters of `t` with at least the required frequencies. A sliding window is the natural fit: expand the right boundary to include characters until the window is valid, then shrink the left boundary as much as possible while the window remains valid. This guarantees that we examine every valid window and keep track of the smallest one.

### Algorithm

1. Build a frequency counter `target` for all characters in `t`.
2. Maintain a frequency counter `current_windows` for characters in the current sliding window, and a counter `fit` representing how many distinct characters have met their required frequency.
3. Expand the window by moving `right`:
   - Add `s[right]` to `current_windows`.
   - If a character's count in the window reaches its target count, increment `fit`.
4. While `fit == len(target)` (window is valid):
   - Update the best answer if the current window is shorter.
   - Try to shrink from the left: remove `s[left]` from `current_windows`.
   - If removing it causes a character's count to drop below its target, decrement `fit` and stop shrinking.
5. Return the substring defined by the best boundaries found.

### Why It Works

The `fit` counter tracks how many **distinct** character types have satisfied their frequency requirement. A window is valid only when `fit == len(target)`. Shrinking from the left while the window stays valid finds the **minimal** valid window ending at the current `right`. Since every character is added and removed at most once, the algorithm is linear.

### Walkthrough

`s = "ADOBECODEBANC"`, `t = "ABC"`

`target = {'A':1, 'B':1, 'C':1}`, `fit` needs to reach `3`.

| right | char | window     | fit | action                                      |
|-------|------|------------|-----|---------------------------------------------|
| 0     | A    | `A`        | 1   | expand                                      |
| 1-2   | D,O  | `ADO`      | 1   | expand                                      |
| 3     | B    | `ADOB`     | 2   | expand                                      |
| 4-5   | E,C  | `ADOBEC`   | 3   | valid → shrink left: remove A → fit=2, stop |
| ...   | ...  | ...        | ... | continue expanding                          |
| 10    | B    | `BECODEB`  | 2   | expand                                      |
| 11    | A    | `BECODEBA` | 3   | valid → shrink to `CODEBA` (len=6)          |
| 12    | N    | `ODEBAN`   | 2   | expand                                      |
| 13    | C    | `ODEBANC`  | 3   | valid → shrink to `BANC` (len=4) ✅         |

Best window: `"BANC"` (length 4) ✅

### Edge Cases

- No valid window exists → `ans_length` stays `1e9` → returns `""` (in Python, `s[0:0] = ""`).
- `t` is a single character → finds the first occurrence.
- All characters of `t` are the same → `fit` tracks only that one character type.
- `s == t` → returns `s`.

---

## Complexity

- **Time**: O(|s| + |t|) — each character is processed at most twice (added once, removed once). Building the target counter takes O(|t|).
- **Space**: O(|Σ|) — where |Σ| is the size of the character set. We store at most one entry per distinct character in both counters.

---

## Key Takeaway

> Minimum Window Substring is the canonical hard-level sliding window problem. The pattern — **expand until valid, shrink while valid, track frequencies with counters** — applies to any "shortest substring containing constraints" problem. The key insight is using a `fit` counter for distinct character types rather than comparing full counter objects at each step, reducing the inner loop overhead from O(|Σ|) to O(1) per shrink operation.