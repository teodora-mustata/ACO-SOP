from parser import parse_all_sop_files
from aco import ACO_SOP

folder = "data"
all_sops = parse_all_sop_files(folder)

with open("aco_results.txt", "w", encoding="utf-8") as out_file:
    for filename, data in all_sops.items():
        print(f"\n--- Rulare pentru {filename} ---")
        out_file.write(f"\n=== {filename} ===\n")

        cost_matrix = data["cost_matrix"]
        constraints = data.get("constraints", [])

        aco_solver = ACO_SOP(cost_matrix, constraints, n_ants=20, n_iter=100)
        result = aco_solver.run(log_file=out_file)

        if result:
            path, total_cost = result
            line_path = " -> ".join(map(str, path))
            print("Soluție:", line_path)
            print("Cost:", total_cost)
            out_file.write(f"Soluție: {line_path}\n")
            out_file.write(f"Cost: {total_cost}\n")
        else:
            print("Nicio soluție validă.")
            out_file.write("Nicio soluție validă.\n")