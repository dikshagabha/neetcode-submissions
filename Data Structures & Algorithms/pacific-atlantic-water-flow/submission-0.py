class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        

        n = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        r, c = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()
        
        def get_path(i, j, visited):
            visited.add((i, j))
           
            for di, dj in n:
                nr, nc =i+di, j+dj
                if nr in range(r) and nc in range(c) and (nr, nc) not in visited and heights[nr][nc]>=heights[i][j]:
                    get_path(nr, nc, visited)
           
        for i in range(r):
            get_path(i, 0, pacific)
        for j in range(c):
            get_path(0, j, pacific)
        
        for i in range(r):
            get_path(i, c-1, atlantic)
        for j in range(c):
            get_path(r-1, j, atlantic)
        
        return list(atlantic & pacific)
        