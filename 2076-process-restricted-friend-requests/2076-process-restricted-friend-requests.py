class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        par = list(range(n))
        bad = [set() for _ in range(n)]
        for x, y in restrictions:
            bad[x].add(y)
            bad[y].add(x)

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x

        res = []
        for u, v in requests:
            a, b = find(u), find(v)
            if a == b:
                res.append(True)
                continue
            if b in bad[a]:
                res.append(False)
                continue
            if len(bad[a]) < len(bad[b]):
                a, b = b, a
            par[b] = a
            for z in bad[b]:
                bad[z].discard(b)
                bad[z].add(a)
                bad[a].add(z)
            bad[b] = set()
            res.append(True)
        return res