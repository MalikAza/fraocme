r"""
Directed graphs stored as `dict[node, list[node]]`.

## When to use

Puzzles described as "node: neighbours" lines: counting paths, finding sources
and sinks, locating critical nodes. For grids, use `fraocme.grid` instead.

## Typical AoC example

>>> from fraocme.graph import count_paths_dag, find_sinks, parse_adjacency_list
>>> graph = parse_adjacency_list("you: a b\na: out\nb: out")
>>> graph
{'you': ['a', 'b'], 'a': ['out'], 'b': ['out']}
>>> count_paths_dag(graph, "you", "out")
2
>>> find_sinks(graph)
{'out'}

## Display

The `format_*` functions return strings (colored) for `Solver.debug`:
`format_graph`, `format_graph_as_tree`, `format_paths`, `format_path_count`, ...
"""

from ._analysis import (
    Graph,
    count_paths_dag,
    count_paths_with_length,
    enumerate_all_paths,
    enumerate_paths_generator,
    find_bottleneck_edges,
    find_critical_nodes,
    find_sinks,
    find_sources,
    get_all_nodes,
    node_path_counts,
    paths_through_node,
    reverse_graph,
)
from ._parser import (
    parse_adjacency_list,
)
from ._printer import (
    format_bottleneck_edges,
    format_critical_nodes,
    format_edge,
    format_edge_set,
    format_graph,
    format_graph_as_tree,
    format_node_importance,
    format_node_set,
    format_path,
    format_path_count,
    format_paths,
    format_paths_by_length,
)

__all__ = [
    "Graph",
    # Analysis - graph properties
    "get_all_nodes",
    "find_sources",
    "find_sinks",
    "reverse_graph",
    # Analysis - path counting
    "count_paths_dag",
    "count_paths_with_length",
    "node_path_counts",
    # Analysis - path enumeration
    "enumerate_all_paths",
    "enumerate_paths_generator",
    "paths_through_node",
    # Analysis - critical elements
    "find_critical_nodes",
    "find_bottleneck_edges",
    # Parser
    "parse_adjacency_list",
    # Printer - basic formatting
    "format_edge",
    "format_edge_set",
    "format_node_set",
    "format_graph",
    "format_graph_as_tree",
    # Printer - analysis formatting
    "format_path",
    "format_paths",
    "format_paths_by_length",
    "format_path_count",
    "format_critical_nodes",
    "format_bottleneck_edges",
    "format_node_importance",
]
