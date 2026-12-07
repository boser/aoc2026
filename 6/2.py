import collections
import networkx as nx
# todo: use networkx

def read_input(filename):
    with open(filename) as f:
        return [l.strip() for l in f.readlines() if l.strip() != '']

def find_nodes_at_distance(x: int, y: int, distance: int) -> list:
    dist_nodes = set()
    for x2 in range(0,100):
        for y2 in range(0,100):
            dist_x = abs(x2-x)
            dist_y = abs(y2-y)
            total_dist = dist_x + dist_y
            if total_dist == distance:
                dist_nodes.add((x2,y2))
    return dist_nodes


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
    
    print(list(g.edges('600')))
    print(list(g.edges('2026')))
    print(list(g.edges('1')))
    print(list(g.edges('2')))
    print(list(g.edges('3')))
    triangulate_1 = nx.shortest_path(g, source='1', target='2026')
    triangulate_2 = nx.shortest_path(g, source='2', target='2026')
    triangulate_3 = nx.shortest_path(g, source='3', target='2026')

    print(triangulate_1, len(triangulate_1))   # 26 - 47,30
    print(triangulate_2, len(triangulate_2))   # 23 - 29,59
    print(triangulate_3, len(triangulate_3))   # 30 - 56,35

    # 1450 is another point

    ring_1 = find_nodes_at_distance(x=47,y=30,distance=25)
    ring_2 = find_nodes_at_distance(x=29,y=59,distance=22)
    ring_3 = find_nodes_at_distance(x=56,y=35,distance=29)
    
    common = list(set(ring_1).intersection(ring_2, ring_3))
    print('ring 1', ring_1)
    print('ring 2', ring_2)
    print('ring 3', ring_3)
    print('common', common) # 28,37 <- this is off by 1

    corners = [node for node, degree in g.degree() if degree == 2]
    print('corners', corners) 
    # 195, 355, 146, 1254
    # 195 and 146 are opposite each other

    triangulate_c1 = nx.shortest_path(g, source='1', target='5')
    triangulate_c2 = nx.shortest_path(g, source='2', target='5')
    triangulate_c3 = nx.shortest_path(g, source='3', target='5')
    ring_1 = find_nodes_at_distance(x=47,y=30,distance=len(triangulate_c1)-1)
    ring_2 = find_nodes_at_distance(x=29,y=59,distance=len(triangulate_c2)-1)
    ring_3 = find_nodes_at_distance(x=56,y=35,distance=len(triangulate_c3)-1)

    common_2 = list(set(ring_1).intersection(ring_2, ring_3))
    print('common2', common_2)

    triangulate_c1 = nx.shortest_path(g, source='1', target='2026')
    triangulate_c2 = nx.shortest_path(g, source='2', target='2026')
    triangulate_c3 = nx.shortest_path(g, source='3', target='2026')
    triangulate_c4 = nx.shortest_path(g, source='55', target='2026')
    triangulate_c5 = nx.shortest_path(g, source='5', target='2026')
    ring_1 = find_nodes_at_distance(x=47,y=30,distance=len(triangulate_c1)-1)
    ring_2 = find_nodes_at_distance(x=29,y=59,distance=len(triangulate_c2)-1)
    ring_3 = find_nodes_at_distance(x=56,y=35,distance=len(triangulate_c3)-1)
    ring_4 = find_nodes_at_distance(x=39,y=26,distance=len(triangulate_c4)-1)
    ring_5 = find_nodes_at_distance(x=55,y=59,distance=len(triangulate_c5)-1)

    common_2 = list(set(ring_1).intersection(ring_2, ring_3, ring_4, ring_5))
    print('common333', common_2)
    
    # 55, lives at 39,26

    # ring_1 = find_nodes_at_distance(x=47,y=30,distance=17)
    # ring_2 = find_nodes_at_distance(x=29,y=59,distance=64)
    # ring_3 = find_nodes_at_distance(x=56,y=35,distance=13)


    # triangulate_c1 = nx.shortest_path(g, source='1', target='355')
    # triangulate_c2 = nx.shortest_path(g, source='2', target='355')
    # triangulate_c3 = nx.shortest_path(g, source='3', target='355')
    # print(triangulate_c1, len(triangulate_c1))   # 49
    # print(triangulate_c2, len(triangulate_c2))   # 38
    # print(triangulate_c3, len(triangulate_c3))   # 35

    # ring_1 = find_nodes_at_distance(x=47,y=30,distance=49)
    # ring_2 = find_nodes_at_distance(x=29,y=59,distance=38)
    # ring_3 = find_nodes_at_distance(x=56,y=35,distance=35)

    # common_2 = list(set(ring_1).intersection(ring_2, ring_3))
    # print('common2', common_2)
    # triangulate_c1 = nx.shortest_path(g, source='1', target='146')
    # triangulate_c2 = nx.shortest_path(g, source='2', target='355')
    # triangulate_c3 = nx.shortest_path(g, source='3', target='355')
    # print(triangulate_c1, len(triangulate_c1))   # 49
    # print(triangulate_c2, len(triangulate_c2))   # 38
    # print(triangulate_c3, len(triangulate_c3))   # 35

    # ring_1 = find_nodes_at_distance(x=47,y=30,distance=49)
    # ring_2 = find_nodes_at_distance(x=29,y=59,distance=38)
    # ring_3 = find_nodes_at_distance(x=56,y=35,distance=35)

    common_2 = list(set(ring_1).intersection(ring_2, ring_3))
    print('common2', common_2)
    

    # (41, 49), (32, 40), (46, 54), (37, 45), (47, 55), (42, 50), (33, 41), (43, 51), (29, 37), (38, 46), (39, 47), (34, 42), (30, 38), (35, 43), (44, 52), (31, 39), (40, 48), (36, 44), (45, 53)

    # lets find 1450
    # triangulate_1 = nx.shortest_path(g, source='1', target='1450')
    # triangulate_2 = nx.shortest_path(g, source='2', target='1450')
    # triangulate_3 = nx.shortest_path(g, source='3', target='1450')

    # print(triangulate_1, len(triangulate_1))   # 24
    # print(triangulate_2, len(triangulate_2))   # 23
    # print(triangulate_3, len(triangulate_3))   # 28

    # ring_1 = find_nodes_at_distance(x=47,y=30,distance=24)
    # ring_2 = find_nodes_at_distance(x=29,y=59,distance=23)
    # ring_3 = find_nodes_at_distance(x=56,y=35,distance=28)

    # common_2 = list(set(ring_1).intersection(ring_2, ring_3))
    # print('common2', common_2)



    # # lets find 1450
    # triangulate_1 = nx.shortest_path(g, source='1', target='89')
    # triangulate_2 = nx.shortest_path(g, source='2', target='89')
    # triangulate_3 = nx.shortest_path(g, source='3', target='89')

    # print(triangulate_1, len(triangulate_1))   # 24
    # print(triangulate_2, len(triangulate_2))   # 23
    # print(triangulate_3, len(triangulate_3))   # 28

    # ring_1 = find_nodes_at_distance(x=47,y=30,distance=23)
    # ring_2 = find_nodes_at_distance(x=29,y=59,distance=24)
    # ring_3 = find_nodes_at_distance(x=56,y=35,distance=27)

    # common_3 = list(set(ring_1).intersection(ring_2, ring_3))
    # print('common3', common_3)

    # # lets find 1450
    # triangulate_1 = nx.shortest_path(g, source='1', target='650')
    # triangulate_2 = nx.shortest_path(g, source='2', target='650')
    # triangulate_3 = nx.shortest_path(g, source='3', target='650')

    # print(triangulate_1, len(triangulate_1))   # 24
    # print(triangulate_2, len(triangulate_2))   # 23
    # print(triangulate_3, len(triangulate_3))   # 28

    # ring_1 = find_nodes_at_distance(x=47,y=30,distance=26)
    # ring_2 = find_nodes_at_distance(x=29,y=59,distance=21)
    # ring_3 = find_nodes_at_distance(x=56,y=35,distance=30)

    # common_4 = list(set(ring_1).intersection(ring_2, ring_3))
    # print('common4', common_4)

    # # lets find 1450
    # triangulate_1 = nx.shortest_path(g, source='1', target='1526')
    # triangulate_2 = nx.shortest_path(g, source='2', target='1526')
    # triangulate_3 = nx.shortest_path(g, source='3', target='1526')

    # print(triangulate_1, len(triangulate_1))   # 24
    # print(triangulate_2, len(triangulate_2))   # 23
    # print(triangulate_3, len(triangulate_3))   # 28

    # ring_1 = find_nodes_at_distance(x=47,y=30,distance=1)
    # ring_2 = find_nodes_at_distance(x=29,y=59,distance=46)
    # ring_3 = find_nodes_at_distance(x=56,y=35,distance=15)

    # common_4 = list(set(ring_1).intersection(ring_2, ring_3))
    # print('common4', common_4)


if __name__ == '__main__':
    main()
