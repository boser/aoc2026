import collections


def read_input(filename):
    with open(filename) as f:
        return [l.strip() for l in f.readlines() if l.strip() != '']


def main():
    input = read_input('input.txt')

    waypoints = 'roygbv'

    directions = input[0]
        
    # need to iterate through each char

    count = 0
    previous_pos = 0
    total_distance = 0
    for next_wp in directions:
        new_pos = waypoints.find(next_wp)
        print('previous pos ', previous_pos, ' new_pos ', new_pos)
        if new_pos > previous_pos:
            print('advance')
            total_distance += (new_pos - previous_pos)
        else:
            print('loop around')
            total_distance += (new_pos - previous_pos) + len(waypoints)
        print('total_distance ', total_distance)
        
        previous_pos = new_pos

    print(total_distance)

if __name__ == '__main__':
    main()
