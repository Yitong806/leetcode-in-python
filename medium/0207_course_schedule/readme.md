# 0207. Course Schedule

## Problem

There are `numCourses` courses labeled from `0` to `numCourses - 1`. You are given an array `prerequisites` where `prerequisites[i] = [a, b]` means you must take course `b` before course `a`.

Return `true` if you can finish all courses (i.e., there is no cycle in the prerequisite dependency graph), and `false` otherwise.

---

## Approach

### DFS Three-Color Cycle Detection

#### Intuition

The prerequisite relationships form a **directed graph** where an edge `b → a` means "course `b` must be taken before course `a`." A valid schedule exists iff this directed graph has **no cycles**.

Each node is assigned a color representing its visitation state:

| Color | Meaning |
|-------|---------|
| `WHITE (0)` | Unvisited — not yet explored |
| `GREY (1)` | Visiting — currently in the DFS recursion stack |
| `BLACK (2)` | Visited — fully explored, no cycle in this subtree |

#### Algorithm

1. Build the graph with edges `b → a` for each `[a, b]`.
2. If a course depends on itself (`a == b`), return `false` immediately.
3. For each `WHITE` node, start DFS:
   - `BLACK` → already safe, return `true`.
   - `GREY` → back-edge detected → **cycle** → return `false`.
   - Mark `GREY`, recurse on all outgoing neighbors.
   - Mark `BLACK` and return `true`.
4. If all nodes are explored with no cycle, return `true`.

#### Complexity

- **Time**: O(V + E) — each node and edge visited once.
- **Space**: O(V + E) — adjacency list plus recursion stack.

---

### BFS Kahn's Algorithm — Topological Sort (Optimal)

#### Intuition

A directed graph has no cycles **if and only if** it admits a topological sort. Kahn's algorithm builds this sort by repeatedly removing nodes with **zero in-degree** (no unmet prerequisites).

If we can remove all nodes this way, the graph is acyclic. If some nodes remain with non-zero in-degree, those nodes are part of a cycle.

#### Algorithm

1. Build the graph with both outgoing and incoming edges for each node.
2. Initialize a queue with all nodes having **zero in-degree** (no prerequisites).
3. While the queue is not empty:
   - Dequeue a node, increment the `count` of processed nodes.
   - For each outgoing neighbor, remove the current node from its in-neighbors list.
   - If the neighbor's in-degree drops to zero, enqueue it.
4. Return `count == numCourses` — if all nodes were processed, no cycle exists.

#### Why It Works

Nodes with zero in-degree represent courses with no remaining prerequisites — they can be taken immediately. Removing them may unlock other courses (reducing their in-degree). If a cycle exists, nodes in the cycle will never reach in-degree zero and thus never be enqueued. The `count` will fall short of `numCourses`.

#### Walkthrough

`numCourses = 4`, `prerequisites = [[1,0],[2,0],[3,1],[3,2]]`

Edges: `0→1, 0→2, 1→3, 2→3`

| step | queue | action | count |
|------|-------|--------|-------|
| 0 | `[0]` | node 0 has in-degree 0 | — |
| 1 | `[]` | dequeue 0, unlock 1 & 2 | 1 |
| 2 | `[1, 2]` | dequeue 1, unlock 3 (partially) | 2 |
| 3 | `[2]` | dequeue 2, unlock 3 (fully) | 3 |
| 4 | `[3]` | dequeue 3 | 4 |

`count = 4 == numCourses` → **true** ✅

`numCourses = 2`, `prerequisites = [[1,0],[0,1]]`

- Both nodes have in-degree 1 → queue starts empty → `count = 0 ≠ 2` → **false** ✅

#### Edge Cases

- No prerequisites (`[]`) → all nodes have in-degree 0 → queue contains all → `count = numCourses` → `true`.
- Self-dependency → caught immediately → `false`.
- Disconnected components → each component is processed independently; cycles in any component cause failure.

---

## Complexity Summary

| Method | Time | Space |
|--------|------|-------|
| DFS 3-Color | O(V + E) | O(V + E) |
| BFS Kahn | O(V + E) | O(V + E) |

Both approaches run in linear time. Kahn's BFS is often preferred in practice because it avoids recursion depth issues and naturally produces a topological order if needed.

---

## Key Takeaway

> Cycle detection in a directed graph is fundamental to dependency resolution (course scheduling, build systems, task pipelines). Two canonical approaches:
> - **DFS 3-color**: elegant, recursive, detects back-edges directly.
> - **Kahn's BFS**: iterative, produces a topological order, avoids recursion limits.
>
> Both are O(V + E). Interview tip: mention both, implement the one you're most comfortable with, and note that Kahn's also answers "what order should I take the courses?" (LC 210).