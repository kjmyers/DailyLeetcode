from typing import List
from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        adj = defaultdict(list)
        visited = [False] * n

        # Build the adjacency list (undirected edges)
        for source, destination in pairs:
            adj[source].append(destination)
            adj[destination].append(source)

        def dfs(start, characters, indices):
            # Iterative DFS to avoid recursion depth limits
            stack = [start]
            visited[start] = True
            while stack:
                vertex = stack.pop()
                characters.append(s[vertex])
                indices.append(vertex)
                for adjacent in adj[vertex]:
                    if not visited[adjacent]:
                        visited[adjacent] = True
                        stack.append(adjacent)

        result = list(s)

        for vertex in range(n):
            # If not covered in a DFS yet
            if not visited[vertex]:
                characters = []
                indices = []

                dfs(vertex, characters, indices)

                # Sort the characters and indices
                characters.sort()
                indices.sort()

                # Place the sorted characters at the sorted indices
                for index, char in zip(indices, characters):
                    result[index] = char

        return "".join(result)
