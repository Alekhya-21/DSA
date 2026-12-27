from collections import deque
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n=len(isConnected)
        graph=[[] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if isConnected[i][j]==1:
                    graph[i].append(j)
        visited=[0]*n
        count=0
        for i in range(n):
            if visited[i]==0:
                count+=1
                visited[i]=1
                queue=deque([i])
                while queue:
                    node=queue.popleft()
                    for neigh in graph[node]:
                        if visited[neigh]==0:
                            visited[neigh]=1
                            queue.append(neigh)
        return count

        
