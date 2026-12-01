# 0236. Lowest Common Ancestor of a Binary Tree

## Problem

Given a binary tree and two nodes `p` and `q` that exist in the tree, return their **lowest common ancestor (LCA)** — the deepest node that has both `p` and `q` as descendants (a node can be a descendant of itself).

---

## Approach

### Path Comparison — Prefix DFS

#### Intuition

The LCA of `p` and `q` is the **last common node** on the paths from the root to each target. If we record the full path from the root to `p` and from the root to `q`, the LCA is the last node where the two paths still match.

#### Algorithm

1. Perform a **preorder DFS** from the root, maintaining a `current_order` list representing the path from the root to the current node.
2. When `p` is found, copy `current_order` into `p_visit` (the path to `p`).
3. When `q` is found, copy `current_order` into `q_visit` (the path to `q`).
4. Backtrack by popping from `current_order` as the recursion unwinds.
5. After both paths are recorded, compare them element by element using `is` (reference equality). The last matching node before they diverge is the LCA.

#### Complexity

- **Time**: O(n) — each node is visited once during DFS.
- **Space**: O(n) — storing the two paths and the recursion stack.

This approach is intuitive and easy to verify visually, but requires extra storage for the full paths.

---

### Postorder DFS — Optimal Single-Pass Solution

#### Intuition

Instead of recording full paths, we can determine the LCA in a **single bottom-up pass**. The key observation:

- A node is the LCA if and only if `p` and `q` are found in **different subtrees** (one in the left, one in the right), or the node **itself is `p` or `q`** and the other target is in one of its subtrees.

#### Algorithm

1. Perform a **postorder DFS** (left → right → root):
   - Recursively search the left subtree for `p` or `q`.
   - Recursively search the right subtree for `p` or `q`.
2. At each node, evaluate:
   - **If both `left` and `right` are non-null**: `p` and `q` were found in different subtrees → this node is the LCA → return it.
   - **If the current node is `p` or `q`**: return the current node (the other target must be in a subtree below, or was already found above).
   - **Otherwise**: return `left or right` — pass whatever was found upward.
3. The root-level return value is the LCA.

#### Why It Works

The postorder traversal propagates "I found `p` or `q`" upward. When a node receives a non-null result from **both** children, it means one target was found on each side — making this node the *lowest* common ancestor. If only one side reports a hit, the LCA must be higher up (or the current node itself is one of the targets).

#### Walkthrough


        3
       / \
      5   1
     / \  / \
    6  2 0  8
      / \
     7   4


Find LCA of `p = 5`, `q = 4`:

| step | node | left result | right result | returns |
|------|------|-------------|--------------|---------|
| leaf 7 | — | — | — | `None` |
| leaf 4 | — | — | — | `4` |
| node 2 | `None` | `4` | `4` |
| leaf 6 | — | — | — | `None` |
| node 5 | `None` | `2` | `5` (self) |
| node 1 | `None` | `None` | `None` |
| root 3 | `5` | `None` | `None` → `5` |

Wait — let's re-evaluate: `p=5, q=4`:
- DFS from `5`: left finds `None`, right finds `2` (which contains `4`). Since `5` itself is `p`, node `5` returns `5`.
- DFS from `3`: left returns `5`, right returns `None` → `3` returns `5`.

LCA = **5** ✅ (node 5 is an ancestor of 4, and a node is its own descendant)

Find LCA of `p = 5`, `q = 1`:

- Node `5` returns `5` (self).
- Node `1` returns `1` (self).
- Root `3`: left = `5`, right = `1` → both non-null → returns **3** ✅

#### Edge Cases

- `p` is an ancestor of `q` (or vice versa) → returns `p` (or `q`) directly.
- `p == q` → returns that node (per problem constraints, this case is excluded, but the logic handles it).

---

## Complexity Summary

| Method | Time | Space |
|--------|------|-------|
| Path comparison (prefix DFS) | O(n) | O(n) |
| Postorder DFS | O(n) | O(h) recursion stack |

Where `n` = number of nodes, `h` = tree height.

---

## Key Takeaway

> The postorder DFS approach is the canonical O(n) single-pass solution for LCA in a binary tree. The pattern — **"return non-null if I found p or q, and check if both sides returned non-null"** — is elegant and widely applicable. It avoids storing paths and works in O(h) space. For repeated LCA queries on the same tree, memoization or binary lifting (RMQ) reduces each query to O(log n) after O(n log n) preprocessing — a common follow-up optimization.