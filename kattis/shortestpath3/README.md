# shortestpath3 — Single Source Shortest Path, Negative Weights

Problem: <https://open.kattis.com/problems/shortestpath3>

## Lösningsidé

Bellman-Ford: relaxera alla bågar upp till N varv. Utan negativa cykler är
avstånden stabila efter högst N−1 varv, så loopen bryter tidigt när inget
längre ändras.

**Negativ-cykel-propagering:** Om bågar fortfarande går att relaxera efter
N varv finns en negativ cykel som är nåbar från källan. Alla noder vars
avstånd fortfarande kan förbättras i ett extra varv markeras som
`-Infinity`, eftersom deras avstånd kan pressas ned obegränsat. Markeringen
propageras sedan med BFS (via `collections.deque`) längs utgående bågar:
varje nod som går att nå från en `-Infinity`-nod saknar också väldefinierat
kortaste avstånd. Noder som aldrig nåddes alls svarar `Impossible`.

## Utdataformat

Per fråga: avståndet, `Impossible` (onåbar) eller `-Infinity` (negativ
cykel på vägen). Tom rad efter varje testfall.

## Komplexitet

O(N·M) per testfall — N varv över M bågar dominerar; cykelmarkering och
BFS-propagering är O(N + M).
