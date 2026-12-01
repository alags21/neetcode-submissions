class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # we essentially want to do bfs on each unexplored land in the matrix, and keep a count of all explored land in the current island while the search is running, when it is done, update the current max island size accordingly.

        exploration = grid
        curr_max = 0
        queue = deque()

        for row_i in range(len(grid)):
            for col_i in range(len(grid[0])):
                # if that square has already been explored or water, skip it
                if exploration[row_i][col_i] in [-1, 0]:
                    continue

                # run bfs on current node
                queue.append((row_i, col_i))
                curr_size = 0
                while queue:
                    r, c = queue.popleft()
                    if exploration[r][c] == -1:
                        continue
                    # mark current node as explored
                    exploration[r][c] = -1
                    # update count
                    curr_size += 1
                    # add top if in bounds and unexplored land
                    if r-1 >= 0 and exploration[r-1][c] == 1:
                        queue.append((r-1, c))
                    # add bottom
                    if r+1 < len(grid) and exploration[r+1][c] == 1:
                        queue.append((r+1, c))
                    
                    # add left
                    if c-1 >= 0 and exploration[r][c-1] == 1:
                        queue.append((r, c-1))
                    
                    # add right
                    if c+1 < len(grid[0]) and exploration[r][c+1] == 1:
                        queue.append((r,c+1))
                
                curr_max = max(curr_max, curr_size)
        
        return curr_max



