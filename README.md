# CP372 Assignment 3 

Python 3.10+; install dependencies from this directory:

```sh
python3 -m pip install -r requirements.txt
python3 main.py
```

Choose fixed or random topology (10–20 routers). Menu commands show topology, inspect any router's routing table, forward packets, trigger a randomly delayed random link failure and compare routes, or visualize/animate the last packet. Close the graphical window to return to the menu. Use a desktop Python environment with a Matplotlib interactive backend for animation.

Example: choose fixed topology, command 2 and R1; command 3 and R1/R10; command 5 to animate; command 4 and R1/R10 for a failure comparison. Enter 0 to exit. A random failure may leave the chosen route unchanged; that is a valid outcome.

```sh
python3 experiments.py
python3 demo.py
python3 -m unittest -v test_simulator
```

For headless environments use `MPLBACKEND=Agg python3 demo.py` and `MPLBACKEND=Agg python3 experiments.py`. Demo produces saved graph captures and prints sample outputs. Experiments use five seeded networks at each size and write CSV and charts to results/. Tests independently compare our algorithm against NetworkX as an oracle only; production routing does not call NetworkX shortest-path functions.

## Files
- main.py: fixed topology and interactive command interface
- network.py: graph construction, seeded random generation, simulated link-state flooding, failures, packet dispatch
- router.py: router-local link-state database, routing table and packet receipt
- dijkstra.py: heap-based shortest paths and reconstruction
- packet.py: mutable packet data
- visualizer.py: topology drawing and hop-by-hop animation
- experiments.py: measurements and plots
- demo.py: reproducible demonstration
- test_simulator.py: automated tests

Assumptions: positive integer symmetric link costs, synchronous link-state convergence with a fresh snapshot after changes, no real sockets or distributed timing. Routing entries exclude self and include unreachable destinations with infinite cost. Each failure is random; repeated failures may partition the network. Timings are machine-dependent. GUI animation is implemented but the headless reference run only verifies saved frames; test the interactive window on your computer.
