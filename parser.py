import os

def parse_sop_file(file_path):
    with open(file_path, 'r') as f:
        lines = f.readlines()

    dimension = 0
    edge_weight_section = []
    reading_matrix = False

    for line in lines:
        line = line.strip()

        if line.startswith("DIMENSION"):
            dimension = int(line.split(":")[1].strip())

        elif line.startswith("EDGE_WEIGHT_SECTION"):
            reading_matrix = True
            continue

        elif reading_matrix:
            if line == "EOF":
                break
            numbers = list(map(int, line.split()))
            edge_weight_section.append(numbers)

    if len(edge_weight_section) == dimension + 1:
        edge_weight_section = edge_weight_section[1:]

    precedence_constraints = []
    for i in range(dimension):
        for j in range(dimension):
            if edge_weight_section[i][j] == -1:
                precedence_constraints.append((i, j))

    return dimension, edge_weight_section, precedence_constraints



def parse_all_sop_files(folder_path):
    sop_data = {}

    for filename in os.listdir(folder_path):
        if filename.lower().endswith(".sop"):
            file_path = os.path.join(folder_path, filename)
            try:
                dim, matrix, constraints = parse_sop_file(file_path)
                sop_data[filename] = {
                    "dimension": dim,
                    "cost_matrix": matrix,
                    "constraints": constraints
                }
                print(f"Parsed {filename} - dim: {dim}")
            except Exception as e:
                print(f"Eroare la fisierul {filename}: {e}")

    return sop_data


folder = "data"
all_sops = parse_all_sop_files(folder)

for name, data in all_sops.items():
    print(f"\n=== {name} ===")
    print(f"Dimensiune: {data['dimension']}")
    for row in data['cost_matrix']:
        print(row)
