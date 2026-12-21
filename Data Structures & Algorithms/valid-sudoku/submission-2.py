class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # 3 things invalidate a board: duplicates in a row, duplicates in a column, and duplicates in a box
        # we can contiuously build these 3 things during an O(n^2) pass with O(1) access/updates using sets to represent each thing

        rows = [set() for _ in range(9)]
        columns = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for row in range(9):
            for column in range(9):
                # box 0 - rows 0-2, columns 0 -2
                # box 1 - rows 0-2, columns 3-5
                # box 2 - rows 0-2, columns 6-8

                # box 3 = rows 3-5, columns 0-2
                # box 4 = rows 3-5, columns = 3-5
                # box 5 = rows 3-5, columns = 6-8

                # pattern im seeing here is that box number = row sets the base (0,3,6), column sets the offset (0,1,2)
                # so we need row to be either 0,3,6 and column to be either 0,1,2
                # so box = (floor(row/3) * 3) + column%3

                box = ((row//3) * 3) + (column // 3)
                curr = board[row][column]
                if curr == ".":
                    continue
                curr = int(curr)
                if curr in rows[row]:
                    return False
                else:
                    rows[row].add(curr)
                
                if curr in columns[column]:
                    return False
                else:
                    columns[column].add(curr)

                if curr in boxes[box]:
                    return False
                else:
                    boxes[box].add(curr)
        
                
        return True
        