class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        m=len(image)
        n=len(image[0])
        visited=[[0 for _ in range(n)] for _ in range(m)]
        def solve(image,row,col,color,m,n,visited,temp):
            delrow=[0,-1,0,1]
            delcol=[-1,0,1,0]
            for i in range(4):
                nrow=delrow[i]+row
                ncol=delcol[i]+col
                if nrow<m and nrow>=0 and ncol<n and ncol>=0 and visited[nrow][ncol]==0 and image[nrow][ncol]==temp:
                    visited[nrow][ncol]=1
                    image[nrow][ncol]=color
                    solve(image,nrow,ncol,color,m,n,visited,temp)
        temp=image[sr][sc]
        image[sr][sc]=color
        visited[sr][sc]=1
        solve(image,sr,sc,color,m,n,visited,temp)
        return image