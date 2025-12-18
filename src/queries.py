from pathlib import Path
from build_graph import build_lifecycle_graph

OUTPUTS_DIR = Path(__file__).resolve().parent.parent / "outputs"
OUTPUTS_DIR.mkdir(exist_ok=True)


def generate_lifecycle_trace(graph, version_id):
    version_node = f"version_{version_id}"
    events = []

    for successor in graph.successors(version_node):
        if graph.nodes[successor]["type"] == "LifecycleEvent":
            events.append(graph.nodes[successor])

    events = sorted(events, key=lambda e: e["event_date"])

    output = []
    output.append(f"LIFECYCLE TRACE — COMPONENT VERSION {version_id}\n")

    for idx, e in enumerate(events, start=1):
        output.append(
            f"{idx}. {e['event_type']} | {e['event_date']} | "
            f"Process ID: {e['process_id']} | Location: {e['location']}"
        )

    return "\n".join(output)


def generate_version_coexistence(graph, component_id):
    component_node = f"component_{component_id}"
    versions = []

    for successor in graph.successors(component_node):
        versions.append(graph.nodes[successor])

    output = []
    output.append(f"VERSION COEXISTENCE — COMPONENT {component_id}\n")

    for v in versions:
        output.append(
            f"- {v['revision_label']} | {v['change_type']} | "
            f"Release date: {v['release_date']} | Status: {v['status']}"
        )

    return "\n".join(output)


def generate_assumptions_timeline(graph):
    factors = [
        graph.nodes[n] for n, data in graph.nodes(data=True)
        if data.get("type") == "SustainabilityFactor"
    ]

    factors = sorted(factors, key=lambda f: f["validity_period"])

    output = []
    output.append("SUSTAINABILITY ASSUMPTIONS — TIMELINE\n")

    for f in factors:
        output.append(
            f"- {f['factor_type']} | Value: {f['value']} | "
            f"Source: {f['source']} | Valid from: {f['validity_period']}"
        )

    return "\n".join(output)


def write_output(filename, content):
    with open(OUTPUTS_DIR / filename, "w", encoding="utf-8") as f:
        f.write(content)


if __name__ == "__main__":
    graph = build_lifecycle_graph()

    write_output(
        "lifecycle_trace_example.txt",
        generate_lifecycle_trace(graph, version_id=101)
    )

    write_output(
        "version_coexistence_example.txt",
        generate_version_coexistence(graph, component_id=1)
    )

    write_output(
        "assumptions_timeline_example.txt",
        generate_assumptions_timeline(graph)
    )

    print("Outputs generated successfully.")
