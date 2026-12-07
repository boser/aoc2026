import collections
import networkx as nx
# todo: use networkx

def read_input(filename):
    with open(filename) as f:
        return [l.strip() for l in f.readlines() if l.strip() != '']



def main():

    input = read_input('input.txt')


    graph = collections.defaultdict(dict)
    g = nx.Graph()

    for line in input:
        v = line.split('-')[0]
        edges = line.split('-')[1].split(',')
        
        for edge in edges:
            g.add_edge(v, edge)
            graph[v][edge] = 1
            graph[edge][v] = 1
    

    lowest_max_d = 99999
    distances = {}
    for node in g:
        m = 0
        distances = nx.single_source_shortest_path_length(g, source=node)
        for n, dist in distances.items():
            m = max(dist, m)
        distances[node] = m

        if m < lowest_max_d:
            print("lowest is ", m, ' node ', node)
            lowest_max_d = m
    
    distances = sorted(distances.items(), key=lambda x: x[1], reverse=True)
    # print('distances', distances)
    # for v, edges in graph.items():
    #     print(v, ' - ' , len(edges))


if __name__ == '__main__':
    main()
