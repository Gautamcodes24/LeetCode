class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adj = defaultdict(list)
        for indx , val in enumerate(equations):
            adj[val[0]].append((val[1],values[indx]))
            adj[val[1]].append((val[0] ,1/values[indx]))
        def bfs(src , tar):
            if src not in adj or tar not in adj:
                return -1
            visit , q = set() , deque([(src,1)])
            visit.add(src)
            while q:
                node , w = q.popleft()
                if node == tar:
                    return w
                for nei , weight in adj[node]:
                    if nei not in visit:
                        visit.add(nei)
                        q.append((nei,w*weight))
            return -1
        return [bfs(src , target) for src , target in queries]