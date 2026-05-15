def check_line(line: list) -> bool:
    dots = line.count(".")

    if len(set(line)) != len(line) - dots + 1:
        return False

    return True


def sudoku_check(board: list) -> bool:
    """
    Function to check if a sudoku board is valid.
    :param board: sudoku board
    :return: True if valid, False otherwise
    """
    small_blocks = [[], [], []]

    for itr in range(9):
        #checking line
        if not check_line(board[itr]): return False

        #checking column
        current_column = [line[itr] for line in board]
        if not check_line(current_column): return False

        #checking small blocks
        if itr % 3 == 0 and itr > 0:
            for block in small_blocks:
                if not check_line(block): return False
            small_blocks = [[], [], []]
        else:
            small_blocks[0] += current_column[:3]
            small_blocks[1] += current_column[3:6]
            small_blocks[2] += current_column[6:9]

    for block in small_blocks:
        if not check_line(block): return False

    return True


if __name__ == '__main__':
    board = []

    print(sudoku_check(board))
