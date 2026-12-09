import collections
import networkx as nx
# todo: use networkx

def read_input(filename):
    with open(filename) as f:
        return [l.strip() for l in f.readlines() if l.strip() != '']
def main():

    input = read_input('input.txt')

    mappy = {}

    stack = ['X']

    for line in input:
        if ' is at ' in line:
            node = line.split(' is at ')[0]
            node_coord = line.split(' is at ')[1]
            node_x = node_coord.split(',')[0]
            node_y = node_coord.split(',')[1]
            if mappy[node]:
                print('node already exists')
            mappy[node] = { 'state': 'known', 'x': int(node_x), 'y': int(node_y)}
        elif ' from ' in line:
            node = line.split(' is ')[0]
            node_coord = line.split(' ')[2]
            shift_x = node_coord.split(',')[0]
            shift_y = node_coord.split(',')[1]
            target = line.split(' ').pop()
            if mappy[node]:
                print('node already exists')
            mappy[node] = { 'state': 'from', 'dx': int(shift_x), 'dy': int(shift_y), 'target': target}
        elif ' between ' in line:
            node = line.split(' ')[0]
            between_start = line.split(' ')[3]
            between_end = line.split(' ')[5]
            if mappy[node]:
                print('node already exists')
            mappy[node] = { 'state': 'between', 'target_start': between_start, 'target_end': between_end }

    # count = 0
    while stack:
        cur_key = stack.pop()
        cur_node = mappy[cur_key]
        
        print('cur key is ', cur_key, cur_node)

        if cur_node['state'] == 'known':
            continue
        elif cur_node['state'] == 'from':
            target = cur_node['target']
            print('going into from', target)

            if mappy[target]['state'] == 'known':
                mappy[cur_key]['state'] = 'known'
                mappy[cur_key]['x'] = mappy[target]['x'] + cur_node['dx']
                mappy[cur_key]['y'] = mappy[target]['y'] + cur_node['dy']
                print(cur_key, 'target is known | we are at', mappy[cur_key]['x'], mappy[cur_key]['x'])
            else:
                stack.append(cur_key)
                stack.append(target)
        elif cur_node['state'] == 'between':
            start = cur_node['target_start']
            end = cur_node['target_end']

            if mappy[start]['state'] == 'known' and mappy[end]['state'] == 'known':
                mappy[cur_key]['state'] = 'known'
                mappy[cur_key]['x'] = (mappy[start]['x'] + mappy[end]['x']) / 2
                mappy[cur_key]['y'] = (mappy[start]['y'] + mappy[end]['y']) / 2
            else:
                stack.append(cur_key)
                if mappy[end]['state'] != 'known':
                    stack.append(end)
                if mappy[start]['state'] != 'known':
                    stack.append(start)
        # count+= 1

        # if count > 5:
        #     break

    print(mappy)
    print(mappy['X'])



if __name__ == '__main__':
    main()
