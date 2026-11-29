class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))

    def find(self, i: int) -> int:
        if self.parent[i] != i:
            self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i: int, j: int) -> None:
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            self.parent[root_i] = root_j


class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        dsu = DSU(n)
        result = []

        for u, v in requests:
            root_u = dsu.find(u)
            root_v = dsu.find(v)

            if root_u == root_v:
                result.append(True)
                continue

            can_connect = True
            for x, y in restrictions:
                root_x = dsu.find(x)
                root_y = dsu.find(y)

                # Check if merging root_u and root_v connects root_x and root_y
                if (root_x == root_u and root_y == root_v) or (
                    root_x == root_v and root_y == root_u
                ):
                    can_connect = False
                    break

            if can_connect:
                dsu.union(root_u, root_v)
                result.append(True)
            else:
                result.append(False)

        return result
