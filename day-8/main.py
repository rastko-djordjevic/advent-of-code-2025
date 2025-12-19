from itertools import combinations
from collections import Counter
import math


class CircuitNode:
    def __init__(self, circuit_id):
        self.circuit_id = circuit_id
        self.parent_circuit_node = self

    def find_and_update_parent_node(self):
        if self.circuit_id == self.parent_circuit_node.circuit_id:
            return self
        self.parent_circuit_node = self.parent_circuit_node.find_and_update_parent_node()
        return self.parent_circuit_node
    
    def union(self, other_node):
        other_root_parent_node = other_node.find_and_update_parent_node()
        self_root_parent_node = self.find_and_update_parent_node()
        if other_root_parent_node.circuit_id != self_root_parent_node.circuit_id:
            other_root_parent_node.parent_circuit_node = self_root_parent_node
            return True
        return False
    

def solve_day(data):
    result_1 = 0
    result_2 = 0
    max_num_of_connections = 1000

    distances = {}
    for point_a, point_b in combinations(data, 2):
        dist = math.sqrt((point_a[0]-point_b[0])**2 + (point_a[1]-point_b[1])**2 + (point_a[2]-point_b[2])**2)
        distances[dist] = (point_a, point_b)
    
    sorted_distances = sorted(distances.items())

    num_of_junctions = len(data)
    num_of_connections = 0
    junctions = {point:CircuitNode(point_ind) for point, point_ind in zip(data, range(len(data)))}
    final_circuit_ids = set(list(range(len(data))))

    # print(junctions)
    for dist, (point_a, point_b) in sorted_distances:
        point_b_final_circuit_id = junctions[point_b].find_and_update_parent_node().circuit_id
        nodes_were_connected = junctions[point_a].union(junctions[point_b])
        if nodes_were_connected:
            final_circuit_ids.discard(point_b_final_circuit_id)
            # print(f"Connecting {point_a} and {point_b} with distance {dist:.2f}")
            # print(num_of_connections, math.prod(sorted(Counter(map(lambda node: node.find_and_update_parent_node().circuit_id, junctions.values())).values())[-3:]))

        num_of_connections += 1
        if num_of_connections == max_num_of_connections:
            result_1 = math.prod(sorted(Counter(map(lambda node: node.find_and_update_parent_node().circuit_id, junctions.values())).values())[-3:])

        if len(final_circuit_ids) == 1:
            print(point_a, point_b)
            result_2 = point_a[0] * point_b[0]
            break
            
    
    # for point, node in junctions.items():
    #     print(f"Point {point} is in circuit {node.find_and_update_parent_node().circuit_id}")
    # print(sorted(Counter(map(lambda node: node.find_and_update_parent_node().circuit_id, junctions.values())).values()))

    return {'result_1': result_1, 'result_2': result_2}

def get_input():
    # with open("input-toy.txt") as f:
    with open("input-real.txt") as f:
        data = f.read().strip().split("\n")
    return [tuple(map(int, line.split(','))) for line in data]

def main():
    data = get_input()
    result = solve_day(data)
    print(f"Results: {result}")

if __name__ == "__main__":
    main()
