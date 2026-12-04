import collections


def read_input(filename):
    with open(filename) as f:
        return [l.strip() for l in f.readlines() if l.strip() != '']


def check_squares(board: dict, x: int, y: int, size: int) -> int:
    num_squares = 0
    

    for offset in range(0,size):
        coord_2_x = x + size - offset
        coord_2_y = y + offset

        coord_3_x = coord_2_x - offset
        coord_3_y = coord_2_y + size - offset

        coord_4_x = x - offset
        coord_4_y = y + size - offset
        try:
            if board[x][y] == '#' \
                and board[coord_2_x][coord_2_y] == '#' \
                and board[coord_3_x][coord_3_y] == '#' \
                and board[coord_4_x][coord_4_y] == '#':
                    num_squares += 1
        except KeyError:
            pass

    return num_squares
    # if size == 1 \
    #     and board[x][y] == '#' \
    #     and board[x+size][y] == '#' \
    #     and board[x][y+size] == '#' \
    #     and board[x+size][y+size] == '#':
    #     return 1

    # rortate by 1 is
    # 0,0 | 4,0,| 0,4 | 4,4
    # 1,0 | 4,1 | 0,3 | 3,4
    # 2,0 | 4,2 | 0,2 | 2,4



def main():
    input = read_input('input.txt')

    max_h = max_w = len(input)

    # read into hashmap first
    board = collections.defaultdict(dict)
    for y, line in enumerate(input):
        for x, char in enumerate(line):
            board[x][y] = char

    x = y = 0

    num = 0
    max_x = max_y = max_h
    for x in range(max_x):
        for y in range(max_y):
            if board[x][y] != '#':
                continue

            max_size = max_x # because can rotate
            s = 1
            for s in range(1, max_size):
                num += check_squares(board=board, x=x,y=y,size=s)

    print(num)

if __name__ == '__main__':
    main()
