"""Kattis: Single Source Shortest Path, Negative Weights (shortestpath3).

Bellman-Ford med detektion och propagering av negativa cykler.

Avstandsrepresentation:
    * ``None``           -- noden ar onabar fran kallan ("Impossible")
    * ``float('-inf')``  -- noden paverkas av en negativ cykel ("-Infinity")
    * annars ``int``     -- kortaste avstandet

Komplexitet: O(N * M) per testfall, dar N ar antal noder och M antal bagar.
"""

import sys
from collections import deque

NEG_INF = float("-inf")


def solve(graph):
    """Kor Bellman-Ford pa ``graph`` och returnera avstandslistan.

    ``graph`` ar en tupel ``(n, edges, source)`` dar ``n`` ar antal noder,
    ``edges`` en lista av riktade bagar ``(u, v, w)`` och ``source`` kallnoden.

    Returnerar en lista ``dist`` med langd ``n`` dar ``dist[v]`` ar ``None``
    (onabar), ``float('-inf')`` (paverkad av negativ cykel) eller kortaste
    avstandet som ``int``.

    Komplexitet: O(N * M).
    """
    n, edges, source = graph
    dist = [None] * n
    dist[source] = 0

    # Relaxera alla bagar upp till N ganger. Utan negativa cykler ar
    # avstanden stabila efter hogst N - 1 varv, sa loopen bryts i fortid.
    for _ in range(n):
        changed = False
        for u, v, w in edges:
            if dist[u] is not None and (dist[v] is None or dist[u] + w < dist[v]):
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break
    else:
        # Fortfarande relaxerbara bagar efter N varv => negativ cykel.
        # Markera direkt paverkade noder och BFS-propagera till allt
        # som gar att na fran dem.
        queue = deque()
        for u, v, w in edges:
            if dist[u] is not None and (dist[v] is None or dist[u] + w < dist[v]):
                if dist[v] != NEG_INF:
                    dist[v] = NEG_INF
                    queue.append(v)

        adj = [[] for _ in range(n)]
        for u, v, _ in edges:
            adj[u].append(v)

        while queue:
            node = queue.popleft()
            for nei in adj[node]:
                if dist[nei] != NEG_INF:
                    dist[nei] = NEG_INF
                    queue.append(nei)

    return dist


def format_distance(d):
    """Formatera ett avstand enligt Kattis utdataformat."""
    if d is None:
        return "Impossible"
    if d == NEG_INF:
        return "-Infinity"
    return str(d)


def main():
    """Las testfall fran stdin tills sentinel '0 0 0 0' eller EOF."""
    tokens = iter(sys.stdin.buffer.read().split())
    out = []
    while True:
        header = [int(t) for _, t in zip(range(4), tokens)]
        if len(header) < 4:
            break  # EOF utan sentinel -- avsluta snyggt.
        n, m, q, s = header
        if n == m == q == s == 0:
            break
        edges = [
            (int(next(tokens)), int(next(tokens)), int(next(tokens)))
            for _ in range(m)
        ]
        dist = solve((n, edges, s))
        for _ in range(q):
            out.append(format_distance(dist[int(next(tokens))]))
        out.append("")  # Tom rad efter varje testfall.
    if out:
        print("\n".join(out))


if __name__ == "__main__":
    main()
