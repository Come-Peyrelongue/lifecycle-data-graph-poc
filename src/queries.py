from build_graph import build_lifecycle_graph


def lifecycle_trace(graph, version_id):
    """Return ordered lifecycle events for a component version."""
    version_node = f"version_{version_id}"
    events = []

    for successor in graph.successors(version_node):
        if graph.nodes[successor]["type"] == "LifecycleEvent":
            events.append(graph.nodes[successor])

    return sorted(events, key=lambda e: e["event_date"])


def versions_coexistence(graph, component_id):
    """Return all versions belonging to a component."""
    component_node = f"component_{component_id}"
    versions = []

    for successor in graph.successors(component_node):
        versions.append(graph.nodes[successor])

    return versions


def assumptions_timeline(graph):
    """Return sustainability factors ordered by validity period."""
    factors = [
        node for node, data in graph.nodes(data=True)
        if data.get("type") == "SustainabilityFactor"
    ]

    return sorted(
        (graph.nodes[f] for f in factors),
        key=lambda x: x["validity_period"]
    )


if __name__ == "__main__":
    G = build_lifecycle_graph()

    print("\nLifecycle trace for FW version 101:")
    for event in lifecycle_trace(G, 101):
        print(event)

    print("\nVersions for component 1:")
    for v in versions_coexistence(G, 1):
        print(v)

    print("\nSustainability assumptions timeline:")
    for f in assumptions_timeline(G):
        print(f)
