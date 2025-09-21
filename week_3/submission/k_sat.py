import random

# ---------- Problem Generator ----------
def generate_k_sat(num_vars, num_clauses, k):
    clauses = []
    for _ in range(num_clauses):
        clause = []
        for _ in range(k):
            var = random.randint(1, num_vars)
            if random.choice([True, False]):
                clause.append(var)   # positive literal
            else:
                clause.append(-var)  # negative literal
        clauses.append(clause)
    return clauses

# ---------- Heuristics ----------
def heuristic_1(clauses, assignment):
    """Count how many clauses are satisfied."""
    return sum(any((lit > 0 and assignment[abs(lit) - 1]) or
                   (lit < 0 and not assignment[abs(lit) - 1]) for lit in clause)
               for clause in clauses)

def heuristic_2(clauses, assignment):
    """Count how many clauses have at least 2 satisfied literals."""
    return sum(1 for clause in clauses if
               len([lit for lit in clause if
                    (lit > 0 and assignment[abs(lit) - 1]) or
                    (lit < 0 and not assignment[abs(lit) - 1])]) > 1)

# ---------- Algorithms ----------
def hill_climbing(clauses, num_vars, heuristic, max_iter=1000):
    assignment = [random.choice([True, False]) for _ in range(num_vars)]
    for _ in range(max_iter):
        if heuristic(clauses, assignment) == len(clauses):
            return assignment
        var = random.randint(0, num_vars - 1)
        new_assignment = assignment.copy()
        new_assignment[var] = not new_assignment[var]
        if heuristic(clauses, new_assignment) >= heuristic(clauses, assignment):
            assignment = new_assignment
    return assignment

def beam_search(clauses, num_vars, heuristic, beam_width=3, max_iter=500):
    beam = [[random.choice([True, False]) for _ in range(num_vars)] for _ in range(beam_width)]
    for _ in range(max_iter):
        new_candidates = []
        for assignment in beam:
            if heuristic(clauses, assignment) == len(clauses):
                return assignment
            for i in range(num_vars):
                new_assignment = assignment.copy()
                new_assignment[i] = not new_assignment[i]
                new_candidates.append(new_assignment)
        beam = sorted(new_candidates, key=lambda x: heuristic(clauses, x), reverse=True)[:beam_width]
    return beam[0]

def vnd(clauses, num_vars, heuristic, max_iter=500):
    assignment = [random.choice([True, False]) for _ in range(num_vars)]
    for _ in range(max_iter):
        if heuristic(clauses, assignment) == len(clauses):
            return assignment
        improved = False
        for i in range(num_vars):
            new_assignment = assignment.copy()
            new_assignment[i] = not new_assignment[i]
            if heuristic(clauses, new_assignment) > heuristic(clauses, assignment):
                assignment = new_assignment
                improved = True
        if not improved:
            break
    return assignment

# ---------- Run & Compare ----------
if __name__ == "__main__":
    num_vars, num_clauses, k = 5, 7, 3   # You can change k (e.g., 3 for 3-SAT, 4 for 4-SAT, etc.)
    clauses = generate_k_sat(num_vars, num_clauses, k)
    print(f"\nGenerated {k}-SAT Clauses:", clauses)

    for idx, heuristic in enumerate([heuristic_1, heuristic_2], start=1):
        print(f"\n=== Using Heuristic {idx} ===")

        hc = hill_climbing(clauses, num_vars, heuristic)
        print("\n--- Hill Climbing ---")
        print("Assignment:", hc)
        print("Score:", heuristic(clauses, hc), "/", len(clauses))

        bs = beam_search(clauses, num_vars, heuristic)
        print("\n--- Beam Search ---")
        print("Assignment:", bs)
        print("Score:", heuristic(clauses, bs), "/", len(clauses))

        vn = vnd(clauses, num_vars, heuristic)
        print("\n--- VND ---")
        print("Assignment:", vn)
        print("Score:", heuristic(clauses, vn), "/", len(clauses))
