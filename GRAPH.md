# GitHub profile and related repositories

[README.md](README.md) is the public GitHub introduction. [AGENTS.md](AGENTS.md) contains editing guidance.

| Site | Owns | Repository documentation |
| --- | --- | --- |
| [sayed.dev](https://sayed.dev/) | Academic CV, research, and academic project details | [README](https://github.com/abusayed0206/abusayed0206.github.io/blob/main/README.md) · [Graph](https://github.com/abusayed0206/abusayed0206.github.io/blob/main/GRAPH.md) · [Agents](https://github.com/abusayed0206/abusayed0206.github.io/blob/main/AGENTS.md) |
| [sayed.app](https://sayed.app/) | Project catalog and domain directory | [README](https://github.com/abusayed0206/sayed.app/blob/main/README.md) · [Graph](https://github.com/abusayed0206/sayed.app/blob/main/GRAPH.md) · [Agents](https://github.com/abusayed0206/sayed.app/blob/main/AGENTS.md) |
| [sayed.page](https://sayed.page/) | Short multilingual introduction and contact links | [README](https://github.com/abusayed0206/abusayed.dev/blob/master/README.md) · [Graph](https://github.com/abusayed0206/abusayed.dev/blob/master/GRAPH.md) · [Agents](https://github.com/abusayed0206/abusayed.dev/blob/master/AGENTS.md) |

Update the owning site first when a fact changes, then check the other three repositories for summaries or links that need the same change. Keep project selection, biographical summaries, and contact roles consistent. Refresh changed repository graphs and [rebuild the combined graph](https://github.com/abusayed0206/abusayed0206.github.io/blob/main/GRAPH.md#combined-local-graph).

## Refresh the profile graph

Run from this checkout with Python and `graphifyy==0.9.112` installed in the same environment.

```sh
python scripts/build-profile-graph.py
graphify cluster-only . --no-label --no-viz
graphify explain "Research Interests"
```

The [graph JSON](graphify-out/graph.json) and [report](graphify-out/GRAPH_REPORT.md) index Markdown headings and relative document references. The site links in this guide document the cross-repository relationships.
