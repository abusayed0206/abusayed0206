"""Build a local Graphify graph from the profile's Markdown documents."""

from pathlib import Path

from graphify.build import build_from_json
from graphify.export import to_json
from graphify.extractors.markdown import extract_markdown


def main():
    root = Path(__file__).resolve().parent.parent
    extraction = {"nodes": [], "edges": []}

    for name in ("README.md", "AGENTS.md", "CLAUDE.md", "GRAPH.md"):
        result = extract_markdown(root / name)
        if result.get("error"):
            raise RuntimeError(f"{name}: {result['error']}")
        extraction["nodes"].extend(result["nodes"])
        extraction["edges"].extend(result["edges"])

    graph = build_from_json(extraction, root=root)
    output = root / "graphify-out" / "graph.json"
    output.parent.mkdir(exist_ok=True)
    if not to_json(graph, {}, str(output), force=True):
        raise RuntimeError(f"Could not write {output}")


if __name__ == "__main__":
    main()
