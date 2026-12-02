class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]  # rows[i]: 인덱스 i 행에서 이미 본 숫자들
        cols = [set() for _ in range(9)]  # cols[i]: 인덱스 i 열에서 이미 본 숫자들
        subboxes = [[set() for _ in range(3)] for _ in range(3)]  # subboxes[i][j]: 인덱스 (i, j) 서브 박스에서 이미 본 숫자들

        for i in range(9):
            for j in range(9):
                n = board[i][j]
                if n == ".":
                    continue
                    
                if (
                    n in rows[i]
                    or n in cols[j]
                    or n in subboxes[i//3][j//3]
                ):
                    return False
                
                rows[i].add(n)
                cols[j].add(n)
                subboxes[i//3][j//3].add(n)

        return True