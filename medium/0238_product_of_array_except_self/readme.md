# 0238. Product of Array Except Self

## Problem

Given an integer array `nums`, return an array `answer` such that `answer[i]` is equal to the product of all the elements of `nums` except `nums[i]`.

The product of any prefix or suffix is guaranteed to fit in a 32-bit integer.

**Constraint**: You must write an algorithm that runs in O(n) time and uses **O(1) extra space** (excluding the output array).

---

## Approach

### Division-Based Solution — Using Total Product

#### Intuition

If we compute the product of **all elements** in the array, then for each index `i`, the answer is simply `total_product / nums[i]` — as long as no zeros are involved.

Zeros require special handling since division by zero is undefined:

- **No zeros**: `answer[i] = total_product / nums[i]` for every index.
- **Exactly one zero**: only the zero-position gets `total_product` (product of all non-zero elements), all other positions get `0`.
- **Two or more zeros**: every position gets `0` (any product except self will include at least one zero).

#### Algorithm

1. Count the number of zeros in `nums`.
2. Compute `all_product` as the product of all **non-zero** elements.
3. Branch based on zero count:
   - **0 zeros**: divide `all_product` by each `nums[i]`.
   - **1 zero**: output `all_product` where `nums[i] == 0`, else `0`.
   - **≥2 zeros**: output all zeros.

#### Complexity

- **Time**: O(n) — one pass to count zeros and compute product, one pass to build answer.
- **Space**: O(1) extra (excluding output).

> **Note**: This approach uses division, which is simpler but technically violates the spirit of the original problem constraint (the official problem prohibits using division). It is included here as an alternative perspective.

---

### O(n) Extra Space — Prefix and Postfix Arrays

#### Intuition

For each index `i`, the product of all elements except `nums[i]` decomposes into:


answer[i] = (product of all elements before i) × (product of all elements after i)


We precompute these independently:

- `prefix[i]`: product of all elements to the **left** of index `i`
- `postfix[i]`: product of all elements to the **right** of index `i`

#### Algorithm

1. Initialize `prefix` and `postfix` arrays with `1`.
2. Left-to-right pass: store the running product before `i` into `prefix[i]`, then multiply `nums[i]` into the running product.
3. Right-to-left pass: store the running product after `i` into `postfix[i]`, then multiply `nums[i]` into the running product.
4. Return `[prefix[i] × postfix[i] for i in range(n)]`.

#### Complexity

- **Time**: O(n)
- **Space**: O(n) extra

---

### O(1) Extra Space — In-Place Answer Array (Optimal)

#### Intuition

Since `prefix[i]` only depends on the running product from the left, and `postfix[i]` only depends on the running product from the right, we don't need separate arrays. We reuse the `answer` array for both passes:

1. First pass (left-to-right): store prefix products in `answer[i]`.
2. Second pass (right-to-left): multiply `answer[i]` by postfix products in-place.

#### Algorithm

1. Initialize `answer` with `1`s.
2. Left-to-right: `answer[i] = prefix_product`, then `prefix_product *= nums[i]`.
3. Right-to-left: `answer[i] *= postfix_product`, then `postfix_product *= nums[i]`.
4. Return `answer`.

#### Why It Works

After the first pass, `answer[i]` holds exactly the prefix product. The second pass overlays the postfix product. Since we only need a running product (not random access to stored values), we compute and apply it on the fly.

#### Walkthrough

`nums = [1, 2, 3, 4]`

**Left-to-right:**

| i | nums[i] | prefix before | answer[i] | prefix after |
|---|---------|---------------|-----------|--------------|
| 0 | 1       | 1             | 1         | 1            |
| 1 | 2       | 1             | 1         | 2            |
| 2 | 3       | 2             | 2         | 6            |
| 3 | 4       | 6             | 6         | 24           |

`answer = [1, 1, 2, 6]`

**Right-to-left:**

| i | nums[i] | postfix before | answer[i] ×= | postfix after |
|---|---------|----------------|--------------|---------------|
| 3 | 4       | 1              | 6 × 1 = 6    | 4             |
| 2 | 3       | 4              | 2 × 4 = 8    | 12            |
| 1 | 2       | 12             | 1 × 12 = 12  | 24            |
| 0 | 1       | 24             | 1 × 24 = 24  | 24            |

Result: `[24, 12, 8, 6]` ✅

#### Edge Cases

- Single element → returns `[1]`.
- Multiple zeros → handled correctly by prefix/postfix (no division needed).

---

## Complexity Summary

| Method                  | Time | Extra Space | Division? |
|-------------------------|------|-------------|-----------|
| Division-based          | O(n) | O(1)        | Yes       |
| Prefix + Postfix arrays | O(n) | O(n)        | No        |
| In-place answer array   | O(n) | O(1)        | No        |

---

## Key Takeaway

> Product of Array Except Self is a masterclass in **prefix/suffix decomposition**. The division-based approach is the simplest but excluded by the official constraint. The prefix-postfix pattern — "split a global computation into independent left and right contributions" — is the robust solution that handles zeros naturally. The O(1) space optimization demonstrates a key technique: **reuse the output array as scratch space**. This decomposition principle extends far beyond this problem (range queries, sliding window aggregates, prefix sums).