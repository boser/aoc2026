import collections


def read_input(filename):
    with open(filename) as f:
        return [l.strip() for l in f.readlines() if l.strip() != '']



def main():
    input = read_input('input.txt')

    total_score = 0
    for line in input:
        print('len line', len(line))
        for size in range(1, len(line)+1):
            stamp_mask = [None] * size
            stamp_valid = True
            for index, character in enumerate(line):
                stamp_index = index % len(stamp_mask)
                if character != '?':
                    if stamp_mask[stamp_index] is None:
                        stamp_mask[stamp_index] = character
                    elif stamp_mask[stamp_index] != character:
                        stamp_valid = False
                        break
            
            if stamp_valid:
                total_score += len(stamp_mask)
                break
                print('stamp valid', stamp_mask)
            print('---')
            # create a stamp mask of length size
            # repeat stamp mask over length of the string
            # if ? increment stamp mask by 0
            # if character increment stamp mask by 1
            # if stamp mask reaches 2, exit and increase size
    print(total_score)



if __name__ == '__main__':
    main()
