import random
import numpy as np

class ACO_SOP:
    def __init__(self, cost_matrix, precedence_constraints, n_ants=10, n_iter=100, alpha=1.0, beta=2.0, rho=0.5, q=100):
        self.cost_matrix = cost_matrix
        self.n = len(cost_matrix)
        self.pheromone = np.ones((self.n, self.n))
        self.eta = np.array([[1 / cost_matrix[i][j] if cost_matrix[i][j] > 0 else 1e-6 for j in range(self.n)] for i in range(self.n)])
        self.n_ants = n_ants
        self.n_iter = n_iter
        self.alpha = alpha
        self.beta = beta
        self.rho = rho
        self.q = q
        self.constraints = precedence_constraints

    def check_constraints(self, path):
        position = {node: i for i, node in enumerate(path)}
        for before, after in self.constraints:
            if before in position and after in position:
                if position[before] > position[after]:
                    return False
        return True

    def construct_solution(self):
        solutions = []
        for _ in range(self.n_ants):
            unvisited = set(range(self.n))
            visited = []

            current = random.choice(list(unvisited))
            visited.append(current)
            unvisited.remove(current)

            while unvisited:
                candidates = self.get_feasible_next_nodes(visited, unvisited)
                if not candidates:
                    break

                probabilities = []
                for next_node in candidates:
                    pher = self.pheromone[current][next_node] ** self.alpha
                    heur = self.eta[current][next_node] ** self.beta
                    probabilities.append(pher * heur)

                total = sum(probabilities)
                if total == 0:
                    break

                probabilities = [p / total for p in probabilities]
                next_node = random.choices(candidates, weights=probabilities, k=1)[0]

                visited.append(next_node)
                unvisited.remove(next_node)
                current = next_node

            if len(visited) == self.n and self.check_constraints(visited):
                solutions.append((visited, self.compute_cost(visited)))
        return solutions

    """
    def compute_cost(self, path):
        return sum(self.cost_matrix[path[i]][path[i+1]] for i in range(len(path) - 1))
    """

    def compute_cost(self, path):
        total = 0
        for i in range(len(path) - 1):
            cost = self.cost_matrix[path[i]][path[i + 1]]
            if cost > 0:
                total += cost
        return total

    def update_pheromones(self, solutions):
        self.pheromone *= (1 - self.rho)
        for path, cost in solutions:
            for i in range(len(path) - 1):
                self.pheromone[path[i]][path[i+1]] += self.q / cost

    def get_feasible_next_nodes(self, visited, unvisited):
        feasible = []
        for node in unvisited:
            valid = True
            for before, after in self.constraints:
                if after == node and before not in visited:
                    valid = False
                    break
            if valid:
                feasible.append(node)
        return feasible

    def run(self, log_file=None):
        best_solution = None
        best_cost = float('inf')

        for epoch in range(self.n_iter):
            solutions = self.construct_solution()
            if not solutions:
                if log_file and epoch % 10 == 0:
                    log_file.write(f"Epoch {epoch}: Nicio soluție validă\n")
                continue

            self.update_pheromones(solutions)
            best_in_iter = min(solutions, key=lambda x: x[1])

            if best_in_iter[1] < best_cost:
                best_solution = best_in_iter
                best_cost = best_in_iter[1]

            if log_file and epoch % 10 == 0:
                path_str = " -> ".join(map(str, best_in_iter[0]))
                log_file.write(f"Epoch {epoch}: Cost {best_in_iter[1]} | Path: {path_str}\n")

        return best_solution


