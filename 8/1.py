import collections
import networkx as nx
# todo: use networkx

def read_input(filename):
    with open(filename) as f:
        return [l.strip() for l in f.readlines() if l.strip() != '']



def main():

    input = read_input('input.txt')

    seed = input[0].split(': ')[1]
    pw_start = int(input[1].split(': ')[1])
    pw_len = int(input[2].split(': ')[1])

    buffer = seed
    start_ptr = 0
    seed_len = 1
    while len(buffer) < pw_start + pw_len:
        if start_ptr % 100000 == 0:
            print('start ptr', start_ptr)
        add_part = buffer[start_ptr:start_ptr+seed_len]
        # print('add part', add_part)
        buffer += add_part[::-1]
        start_ptr += 1
        seed_len += 1
    #     print('buffer ' , start_ptr,  ': ', buffer)
    # print('buffer end ', buffer)

    print(buffer[pw_start-1:pw_start+pw_len-1])

if __name__ == '__main__':
    main()
