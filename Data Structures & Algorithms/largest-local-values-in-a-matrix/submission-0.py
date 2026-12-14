class Solution:
    def largestLocal(self, grid: List[List[int]]) -> List[List[int]]:
        n = len(grid)
        #res = [[0]*(n-2)]*(n-2)

        # for j in range(n):
        #     for i in range(n-2):
        #         curmax = max(grid[j][i:i+3])
        #         print(curmax)

        res = []
        neigh = [(0, 1), (1, 0), (-1, 0), (0, -1), (-1, -1), (1, 1), (-1, 1), (1, -1)]
        for i in range(1, n-1):
            temp = []
            for j in range(1, n-1):
                curmax = grid[i][j]
                for di, dj in neigh:
                    curmax=max(curmax, grid[i+di][j+dj])
                temp.append(curmax)
            res.append(temp)
        return res
           