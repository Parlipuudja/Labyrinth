# Labürint

A maze game built with Python Turtle graphics where maze walls are generated from binary-encoded numbers, featuring branching story events set in the Kopli district of Tallinn.

## Demo

![A finished maze gameplay](LabyrinthV3.png)

More screenshots and a gameplay video in [Archive/](Archive/):
- [labü1tulemus.png](Archive/labü1/labü1tulemus.png) — first iteration render
- [labü2tulemus.png](Archive/labü2/labü2tulemus.png) — second iteration
- [labü2video.mp4](Archive/labü2/labü2video.mp4) — gameplay demo

## Motivation

Instead of using standard maze generation algorithms, we used binary number encoding. Each row and column of the maze grid is defined by a decimal number whose binary representation determines which cells are walls (1) and which are passages (0).

For example, the decimal number `946` in binary is `1110110010`, which draws a specific wall pattern across 10 cells:

```
946 → 1 1 1 0 1 1 0 0 1 0
      ██████░░████░░░░██░░
```

A full maze is defined by two number sequences — one for row walls, one for column walls. This makes mazes compact, reproducible, and shareable as a pair of number strings.

## Features

- **Binary-encoded maze generation** — row and column wall patterns from decimal/binary number sequences
- **Arrow key movement** - unfortunately no wall collision detection, *yet*
- **Branching story events** — dialogue choices with different outcomes, set in Kopli, Tallinn
- **Multiple pre-configured "saves"** with different maze layouts, starting positions, and narratives
- **Red player trail** showing your path through the maze

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3 |
| Graphics | turtle (standard library) |
| Dependencies | None — standard library only (turtle, time) |

## Getting Started

```bash
python3 Labyrinth.py
```

- The game loads a pre-configured save by default
- Use **arrow keys** to navigate
- Story events trigger at specific maze coordinates — choose wisely

## Project Structure

```
├── Labyrinth.py            # Main game (433 lines)
├── Archive/
│   ├── OGlabürint.png     # Screenshot with debug grid overlay
│   ├── ressursid.txt       # Learning resources
│   ├── labü1/             # Iteration 1 — basic grid drawing
│   ├── labü2/             # Iteration 2 — player movement + events (with video)
│   └── labü3/             # Iterations 3–4 — refined event system, state management
└── README.md
```

The Archive contains 4 iterations (8 Python files total) showing the project's evolution from basic grid rendering to full gameplay with branching narratives.

## What I Learned

- **How to build a programming project in Python** — Although I did snippets of code before this in Python, to learn the basics and to develop my thinking, this was the first code that I worked on for more than a week - about exactly a month, was this? Dedication is a hell of a panacea.

- **How to build a programming project with friends!** — This was my very first programming project that I did not do by myself. Although I was the "heaviest coder", this project taught me the very first steps of collaboration - perhaps the most important was to talk together, often. 

- **Build, test, learn - mine, craft, explore!** — Quite likely because I wasn't able to think very far about a project at that time, I had in retrospect the very good mindset of building something small and modular, and then improving upon in. 500 self-coded lines of code - that doesn't really happen that often anymore, does it?

## Team

*Team `01101110 01101111 00100000 01100010 01101001 01110100 01100011 01101000 01100101 01110011 00111111`*

Marie Aamisepp, Hendrik Pärli, Reti Reinik, Sigrid Siinmaa
