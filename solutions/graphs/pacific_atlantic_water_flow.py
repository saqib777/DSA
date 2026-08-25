# Algorithm: Reverse BFS from Ocean Borders
# Time Complexity:  O(m * n) — each cell visited at most twice
# Space Complexity: O(m * n) — visited sets

from collections import deque


def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:
    """
    Rain water flows from a cell to adjacent cells with equal or lower height.
    Pacific ocean touches the top and left borders.
    Atlantic ocean touches the bottom and right borders.

    Find all cells from which water can reach BOTH oceans.

    Naive approach: DFS from every cell — O(m^2 * n^2), too slow.

    Reverse BFS approach:
    Instead of asking "can water flow from this cell to the ocean?",
    ask "from which cells can water flow TO this border?"
    BFS inward from each ocean border, moving to cells with
    EQUAL OR GREATER height (reverse of water flow direction).

    Cells reachable from both Pacific and Atlantic borders are the answer.
    """
    if not heights or not heights[0]:
        return []

    rows, cols = len(heights), len(heights[0])
    directions = [(0,1),(0,-1),(1,0),(-1,0)]

    def bfs(starts: list) -> set:
        visited = set(starts)
        queue   = deque(starts)
        while queue:
            r, c = queue.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (0 <= nr < rows and 0 <= nc < cols and
                        (nr, nc) not in visited and
                        heights[nr][nc] >= heights[r][c]):
                    visited.add((nr, nc))
                    queue.append((nr, nc))
        return visited

    pacific_starts  = [(0, c) for c in range(cols)] + [(r, 0) for r in range(1, rows)]
    atlantic_starts = [(rows-1, c) for c in range(cols)] + [(r, cols-1) for r in range(rows-1)]

    pacific_reach  = bfs(pacific_starts)
    atlantic_reach = bfs(atlantic_starts)

    return sorted([list(cell) for cell in pacific_reach & atlantic_reach])


if __name__ == "__main__":
    heights = [
        [1,2,2,3,5],
        [3,2,3,4,4],
        [2,4,5,3,1],
        [6,7,1,4,5],
        [5,1,1,2,4],
    ]
    print(pacific_atlantic(heights))
    # [[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]

    print(pacific_atlantic([[1]]))           # [[0,0]]
    print(pacific_atlantic([[1,2],[2,1]]))   # [[0,1],[1,0]]
