from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        @cache
        def dfs(i: int, j: int, diff: int) -> bool:
            # Base case: reached the end of both strings
            if i == n1 and j == n2:
                return diff == 0

            # Case 1: s1[i] is a digit -> parse all possible multi-digit numbers
            if i < n1 and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, n1)):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True
                return False

            # Case 2: s2[j] is a digit -> parse all possible multi-digit numbers
            if j < n2 and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, n2)):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True
                return False

            # Case 3: No unconsumed wildcards (diff == 0) -> letters must match
            if diff == 0:
                if i < n1 and j < n2 and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)
                return False

            # Case 4: s1 has unconsumed wildcards (diff > 0) -> consume with s2's letter
            if diff > 0:
                if j < n2:
                    return dfs(i, j + 1, diff - 1)
                return False

            # Case 5: s2 has unconsumed wildcards (diff < 0) -> consume with s1's letter
            if diff < 0:
                if i < n1:
                    return dfs(i + 1, j, diff + 1)
                return False

            return False

        return dfs(0, 0, 0)
