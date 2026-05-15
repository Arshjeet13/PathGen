import math
import rustworkx as rx


def build_graph_from_edges(edges_array, num_nodes):
    graph = rx.PyDiGraph()
    for node_idx in range(num_nodes):
        graph.add_node(node_idx)
    for edge in edges_array:
        u = int(edge[0])
        v = int(edge[1])
        w = float(edge[2])
        graph.add_edge(u, v, w)
        graph.add_edge(v, u, w)
    return graph


def a_star(graph, nodes, start_node_idx, target_node_idx, z_scale=1.0):
    # z_scale must match the scaling used during edge-weight computation,
    # otherwise the heuristic can overestimate and break A*'s admissibility.
    def goal_fn(current_node_idx):
        return current_node_idx == target_node_idx

    def edge_cost_fn(edge_weight):
        return edge_weight

    def estimate_cost_fn(current_node_idx):
        dx = float(nodes[current_node_idx][0] - nodes[target_node_idx][0])
        dy = float(nodes[current_node_idx][1] - nodes[target_node_idx][1])
        dz = float(nodes[current_node_idx][2] - nodes[target_node_idx][2])
        return float(math.sqrt(dx ** 2 + dy ** 2 + (z_scale * dz) ** 2))

    return rx.digraph_astar_shortest_path(
        graph, start_node_idx, goal_fn, edge_cost_fn, estimate_cost_fn
    )
