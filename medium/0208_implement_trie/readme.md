# 0208. Implement Trie (Prefix Tree)

## Problem

A trie (pronounced as "try") or prefix tree is a tree data structure used to efficiently store and retrieve keys in a dataset of strings. Implement the `Trie` class with the following methods:

- `insert(word)`: Inserts the string `word` into the trie.
- `search(word)`: Returns `true` if the string `word` is in the trie (i.e., was inserted before), and `false` otherwise.
- `startsWith(prefix)`: Returns `true` if there is a previously inserted string that has the prefix `prefix`, and `false` otherwise.

---

## Approach: Prefix Tree with Hash-Map Children

### Intuition

A Trie is a multi-way tree where each node represents a character. Words that share a common prefix also share the same path from the root. This makes prefix-based lookups extremely efficient — no need to scan all stored words.

### Structure

- Each `TreeNode` has:
  - `c`: the character it represents.
  - `children`: a dictionary mapping a character (or the `EOW` sentinel) to its child `TreeNode`.
- `EOW` (End-Of-Word) is a sentinel marker stored as a special child key to distinguish whether a node is the terminal node of a complete inserted word.

### Operations

#### Insert

1. Start at the `root`.
2. For each character `c` in `word`:
   - If `c` is not in the current node's `children`, create a new `TreeNode(c)` and add it.
   - Move to the child node.
3. After consuming all characters, insert the `EOW` sentinel as a child to mark the end of a complete word.

#### Search

1. Start at the `root`.
2. For each character `c` in `word`:
   - If `c` is not in the current node's `children`, return `false`.
   - Move to the child node.
3. After consuming all characters, return `true` only if the `EOW` sentinel exists in the final node's `children`.

This distinction is critical: `"app"` may exist as a prefix of `"apple"`, but `search("app")` should return `false` unless `"app"` was explicitly inserted.

#### StartsWith

1. Start at the `root`.
2. For each character `c` in `prefix`:
   - If `c` is not in the current node's `children`, return `false`.
   - Move to the child node.
3. If all characters are found, return `true` — we only need to confirm the prefix path exists; no `EOW` check is needed.

### Why It Works

The trie exploits **prefix sharing**: common prefixes consume the same nodes, making both storage and lookup efficient for string datasets with overlapping prefixes. The `EOW` sentinel cleanly separates "prefix exists" from "word exists."

### Walkthrough

Operations: `insert("apple")`, `search("apple")`, `search("app")`, `startsWith("app")`, `insert("app")`, `search("app")`


After insert("apple"):
root
 └─ 'a'
     └─ 'p'
         └─ 'p'
             └─ 'l'
                 └─ 'e'
                     └─ EOW ✓

search("apple") → follows a→p→p→l→e, EOW found → true ✅
search("app")   → follows a→p→p, EOW NOT found → false ✅
startsWith("app") → follows a→p→p, all chars found → true ✅

After insert("app"):
                     └─ EOW ✓  (added at 'p')

search("app") → follows a→p→p, EOW found → true ✅


---

## Complexity

| Operation | Time | Space |
|-----------|------|-------|
| `insert(word)` | O(L) where L = len(word) | O(L) per new word |
| `search(word)` | O(L) | O(1) |
| `startsWith(prefix)` | O(L) | O(1) |

All operations are proportional to the length of the input string, independent of how many words are stored.

---

## Key Takeaway

> Trie is the go-to data structure whenever prefix-based operations dominate (autocomplete, spell checkers, IP routing). The core pattern — **traverse or create nodes character by character, mark word boundaries with a sentinel** — is simple but powerful. Using a hash map for children allows arbitrary character sets; using a fixed-size array (e.g., length 26 for lowercase letters) is a common space-time trade-off variant.