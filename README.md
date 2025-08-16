# Sequential Ordering Problem (SOP) Solver – Ant Colony Optimization 🐜

This project implements an **Ant Colony Optimization (ACO)** algorithm to solve the **Sequential Ordering Problem (SOP)**, a combinatorial optimization problem that extends the Traveling Salesman Problem (TSP) with **precedence constraints**.

---

## Project Scope & Features

- **Problem:** Find a minimal-cost Hamiltonian path in a directed graph while respecting precedence constraints.  
- **Algorithm:** Ant Colony Optimization adapted for discrete SOP instances.  
  - Constructs feasible solutions respecting precedence rules  
  - Uses pheromone trails and heuristic information for guided search  
  - Supports parameter tuning (number of ants, iterations, alpha, beta, evaporation)  
- **Testing:** Works on TSPLIB SOP instances (small to medium sizes).  
- **Analysis:** Tracks solution quality, convergence, and computation time.  
