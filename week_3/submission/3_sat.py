import random

def generate_3sat(num_vars, num_clauses):
    clauses = []
    for _ in range(num_clauses):
        clause = []
        for _ in range(3):
            var = random.randint(1, num_vars)
            lit = f"x{var}"
            if random.choice([True, False]):
                clause.append(lit)
            else:
                clause.append(f"-{lit}")
        clauses.append(clause)
    return clauses

def evaluate(clauses, assignment):
    satisfied = 0
    for clause in clauses:
        if any((lit[0] != "-" and assignment[lit]) or (lit[0] == "-" and not assignment[lit[1:]]) for lit in clause):
            satisfied += 1
    return satisfied

def hill_climbing(clauses, num_vars, max_iter=1000):
    assignment = {f"x{i}": random.choice([True, False]) for i in range(1, num_vars + 1)}
    for _ in range(max_iter):
        if evaluate(clauses, assignment) == len(clauses):
            return assignment
        var = f"x{random.randint(1, num_vars)}"
        new_assignment = assignment.copy()
        new_assignment[var] = not new_assignment[var]
        if evaluate(clauses, new_assignment) >= evaluate(clauses, assignment):
            assignment = new_assignment
    return assignment

def beam_search(clauses, num_vars, beam_width=3, max_iter=500):
    beam = []
    for _ in range(beam_width):
        beam.append({f"x{i}": random.choice([True, False]) for i in range(1, num_vars + 1)})
    for _ in range(max_iter):
        new_candidates = []
        for assignment in beam:
            if evaluate(clauses, assignment) == len(clauses):
                return assignment
            for i in range(1, num_vars + 1):
                var = f"x{i}"
                new_assignment = assignment.copy()
                new_assignment[var] = not new_assignment[var]
                new_candidates.append(new_assignment)
        beam = sorted(new_candidates, key=lambda x: evaluate(clauses, x), reverse=True)[:beam_width]
    return beam[0]

def vnd(clauses, num_vars, max_iter=500):
    assignment = {f"x{i}": random.choice([True, False]) for i in range(1, num_vars + 1)}
    for _ in range(max_iter):
        if evaluate(clauses, assignment) == len(clauses):
            return assignment
        improved = False
        for i in range(1, num_vars + 1):
            var = f"x{i}"
            new_assignment = assignment.copy()
            new_assignment[var] = not new_assignment[var]
            if evaluate(clauses, new_assignment) > evaluate(clauses, assignment):
                assignment = new_assignment
                improved = True
        if not improved:
            break
    return assignment

if __name__ == "__main__":
    # Fixed values (no user input)
    num_vars = 4
    num_clauses = 6

    clauses = generate_3sat(num_vars, num_clauses)
    print("\nGenerated Clauses:", clauses)

    hc = hill_climbing(clauses, num_vars)
    print("\n--- Hill Climbing ---")
    print("Assignment:", hc)
    print("Satisfied Clauses:", evaluate(clauses, hc), "/", len(clauses))

    bs = beam_search(clauses, num_vars)
    print("\n--- Beam Search ---")
    print("Assignment:", bs)
    print("Satisfied Clauses:", evaluate(clauses, bs), "/", len(clauses))

    vn = vnd(clauses, num_vars)
    print("\n--- VND ---")
    print("Assignment:", vn)
    print("Satisfied Clauses:", evaluate(clauses, vn), "/", len(clauses))
