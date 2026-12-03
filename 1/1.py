import collections


def read_input(filename):
    with open(filename) as f:
        return [l.strip() for l in f.readlines() if l.strip() != '']


def main():
    input = read_input('input.txt')

    ids = collections.defaultdict(int)

    for line in input:
        ids[line]+=1

    sorted_ids = sorted(ids.items(), key=lambda kv: kv[1], reverse=True)

    print(sorted_ids[:3])
    print(140*944*228)


    print(sorted_ids)
    print(106*303*435)

if __name__ == '__main__':
    main()
