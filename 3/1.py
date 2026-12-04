import collections


def read_input(filename):
    with open(filename) as f:
        return [l.strip() for l in f.readlines() if l.strip() != '']


def check_square(board: dict, x: int, y: int, size: int):
    if board[x][y] == '#' \
        and board[x+size][y] == '#' \
        and board[x][y+size] == '#' \
        and board[x+size][y+size] == '#':
        return True
    return False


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

            max_size = min(max_x - x, max_y - y)
            
            s = 1
            for s in range(1, max_size):
                if check_square(board=board, x=x,y=y,size=s):
                    num+=1

    print(num)

if __name__ == '__main__':
    main()
