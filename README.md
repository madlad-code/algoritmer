# algoritmer

Samlingsrepo för tävlingsprogrammering och kurslösningar (LTH).

## Syfte

Ett ställe för lösningar till Kattis-problem och algoritmuppgifter från
kurser, med fokus på ren separation mellan algoritm och I/O samt
automatiska tester mot exempeldata.

## Struktur

```
algoritmer/
├── kattis/
│   └── <problem-id>/
│       ├── losning.py      # Lösningen (solve() + main())
│       ├── README.md       # Problemlänk, lösningsidé, komplexitet
│       └── tests/          # Exempeldata (*.in/*.ans) + pytest-tester
├── .github/workflows/ci.yml
└── README.md
```

Varje lösning har en ren `solve()`-funktion (algoritmen) och en `main()`
som sköter stdin/stdout enligt Kattis format.

## Köra tester

```bash
python3 -m venv .venv
.venv/bin/pip install pytest
.venv/bin/pytest
```

Testerna kör varje lösning som subprocess mot exempelfilerna i `tests/`
och jämför utdata exakt, precis som Kattis gör.

## Problem

| Problem | Teknik | Komplexitet |
|---|---|---|
| [shortestpath3](kattis/shortestpath3/) | Bellman-Ford + negativ-cykel-propagering (BFS) | O(N·M) |
