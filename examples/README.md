# Example days

Runnable solutions showing each domain of fraocme. Run them from this
directory (`fraocme run` looks for `./days`):

```bash
cd examples
fraocme run <day> --debug
```

Days `00-99` cover general utilities, days `100-199` the grid. The same days run
in CI (`tests/test_examples.py`). The API reference is on the
[documentation site](https://malikaza.github.io/fraocme/).

| Day | Domain | What it shows |
|---|---|---|
| 0 | `fraocme`, `fraocme.profiling`, `fraocme.ui` | `Solver`, `@timed`, `@benchmark`, debug helpers |
| 1 | `fraocme.parse` | every parser |
| 2 | `fraocme.sequences` | counting, chunks, windows, rotate, flatten |
| 3 | `fraocme.math` | digits, gcd/lcm, divisors, wrap |
| 4 | `fraocme.ranges` | overlap, merge, coverage |
| 5 | `fraocme.geometry` | largest rectangle between red tiles |
| 6 | `fraocme.graph` | path counting and enumeration, critical nodes |
| 7 | `fraocme.cycle` | cycle detection and its formatters |
| 101 | `fraocme.grid` | guard patrol: directions, neighbors, immutable updates |
| 102 | `fraocme.grid` | `format_grid*` display functions |
| 103 | `fraocme.grid` | `animate_grid*` animations |
| 104 | `fraocme.grid` | `bfs`, `dijkstra`, `a_star` |
| 105 | `fraocme.geometry`, `fraocme.grid` | rectangles inside a polygon outline |
