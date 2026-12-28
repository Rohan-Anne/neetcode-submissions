class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        if n == 1 and trust == []:
            return 1
        outgoing = dict()
        ingoing = dict()
        # Build graph from trust list
        for i in range(len(trust)):
            if trust[i][0] not in outgoing:
                outgoing[trust[i][0]] = set()
            outgoing[trust[i][0]].add(trust[i][1])
            if trust[i][1] not in ingoing:
                ingoing[trust[i][1]] = set()
            ingoing[trust[i][1]].add(trust[i][0])
        # Check for town judge
        for i in range(1, n + 1):
            if i not in outgoing and i in ingoing:
                if len(ingoing[i]) == n - 1:
                    return i
        return -1
        

