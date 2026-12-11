
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # Check rows
        for row in range(9):
            seen = set()

            for i in range(9):
                x = board[row][i]

                if x == '.':
                    continue

                if x in seen:
                    return False

                seen.add(x)

        # Check columns
        for col in range(9):
            seen = set()

            for i in range(9):
                x = board[i][col]

                if x == '.':
                    continue

                if x in seen:
                    return False

                seen.add(x)

        # Check 3x3 boxes
        for square in range(9):
            seen = set()

            for i in range(3):
                for j in range(3):

                    row = (square // 3) * 3 + i
                    col = (square % 3) * 3 + j

                    x = board[row][col]

                    if x == '.':
                        continue

                    if x in seen:
                        return False

                    seen.add(x)

        return True
