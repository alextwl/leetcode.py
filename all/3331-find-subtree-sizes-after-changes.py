'''
2026/11/21 daily challenge

depth first search approach
'''


class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        n = len(s)
        children = [[] for _ in s]

        for node in range(1, n):
            children[parent[node]].append(node)

        deepest = {}  # deepest[c] = the deepest node of char c
        ans = [1] * n

        def dfs(curr_node):
            curr_char = s[curr_node]
            ancestor_node = deepest.get(curr_char, -1)

            deepest[curr_char] = curr_node
            for child_node in children[curr_node]:
                dfs(child_node)

            # pop curr node, recover the state of the deepest
            deepest[curr_char] = ancestor_node

            if curr_node:
                # calculate only non-root nodes
                curr_parent_node = ancestor_node if ancestor_node != -1 else parent[curr_node]
                ans[curr_parent_node] += ans[curr_node]

        dfs(0)
        return ans

