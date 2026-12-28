class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m=len(grid)
        n=len(grid[0])
        visited=[[0 for _ in range(n)] for _ in range(m)]
        def dfs(row,col,m,n):
            delrow=[0,-1,0,1]
            delcol=[-1,0,1,0]
            for i in range(4):
                nrow=delrow[i]+row
                ncol=delcol[i]+col
                if nrow>=0 and nrow<m and ncol>=0 and ncol<n and grid[nrow][ncol]=="1" and visited[nrow][ncol]==0:
                    visited[nrow][ncol]=1
                    dfs(nrow,ncol,m,n)
        count=0
        for i in range(m):
            for j in range(n):
                if visited[i][j]==0 and grid[i][j]=="1":
                    visited[i][j]=1
                    count+=1
                    dfs(i,j,m,n)
        return count
