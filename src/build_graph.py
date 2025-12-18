import networkx as nx
from utils import load_json


def build_lifecycle_graph():
    G = nx.DiGraph()

    # Load data
    components = load_json("components.json")
    versions = load_json("component_versions.json")
    events = load_json("lifecycle_events.json")
    processes = load_json("processes.json")
    factors = load_json("sustainability_factors.json")

    # Add components
    for c in components:
        G.add_node(
            f"component_{c['component_id']}",
            type="Component",
            **c
        )

    # Add component versions
    for v in versions:
        version_node = f"version_{v['version_id']}"
        component_node = f"component_{v['component_id']}"

        G.add_node(version_node, type="ComponentVersion", **v)
        G.add_edge(component_node, version_node, relation="HAS_VERSION")

    # Add processes
    for p in processes:
        G.add_node(
            f"process_{p['process_id']}",
            type="Process",
            **p
        )

    # Add sustainability factors
    for f in factors:
        G.add_node(
            f"factor_{f['factor_id']}",
            type="SustainabilityFactor",
            **f
        )

    # Add lifecycle events
    for e in events:
        event_node = f"event_{e['event_id']}"
        version_node = f"version_{e['version_id']}"
        process_node = f"process_{e['process_id']}"

        G.add_node(event_node, type="LifecycleEvent", **e)
        G.add_edge(version_node, event_node, relation="UNDERGOES")
        G.add_edge(event_node, process_node, relation="USES_PROCESS")

    return G


if __name__ == "__main__":
    graph = build_lifecycle_graph()
    print(f"Graph built with {graph.number_of_nodes()} nodes and {graph.number_of_edges()} edges.")
