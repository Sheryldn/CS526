import sys
from collections import deque

def parse_and_validate(filename):
    try:
        with open(filename, 'r') as f:
            lines = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)

    if not lines:
        print("Invalid input: File is empty.")
        sys.exit(1)

    
    try:
        n = int(lines[0])
        if n <= 0:
            raise ValueError
    except ValueError:
        print(f"Invalid input: First non-blank line '{lines[0]}' is not a positive integer.")
        sys.exit(1)

    
    if len(lines) - 1 != 2 * n:
        print(f"Invalid input: Expected {2 * n} person lines after n={n}, but found {len(lines) - 1}.")
        sys.exit(1)

    men_lines = lines[1 : n + 1]
    women_lines = lines[n + 1 : 2 * n + 1]

    men_order = []
    women_order = []
    all_names = set()
    men_prefs_raw = {}
    women_prefs_raw = {}

    
    for line in men_lines:
        parts = line.split()
        name = parts[0]
        
        if name in all_names:
            print(f"Invalid input: Duplicate person name '{name}' found.")
            sys.exit(1)
        all_names.add(name)
        men_order.append(name)
        men_prefs_raw[name] = parts[1:]

    
    for line in women_lines:
        parts = line.split()
        name = parts[0]
        
        if name in all_names:
            print(f"Invalid input: Duplicate person name '{name}' found.")
            sys.exit(1)
        all_names.add(name)
        women_order.append(name)
        women_prefs_raw[name] = parts[1:]

    men_set = set(men_order)
    women_set = set(women_order)

    
    for man, prefs in men_prefs_raw.items():
        if len(prefs) != n or set(prefs) != women_set:
            print(f"Invalid input: Man '{man}' does not list each of the {n} women exactly once.")
            sys.exit(1)

    for woman, prefs in women_prefs_raw.items():
        if len(prefs) != n or set(prefs) != men_set:
            print(f"Invalid input: Woman '{woman}' does not list each of the {n} men exactly once.")
            sys.exit(1)

    return lines, n, men_order, women_order, men_prefs_raw, women_prefs_raw

def gale_shapley(men_order, women_order, men_prefs, women_prefs):
    
    women_rank = {}
    for w in women_order:
        women_rank[w] = {m: rank for rank, m in enumerate(women_prefs[w])}

     
    next_proposal_idx = {m: 0 for m in men_order}
    
    
    woman_partner = {}
    
    
    free_men = deque(men_order)

    while free_men:
        m = free_men.popleft()
        
        w = men_prefs[m][next_proposal_idx[m]]
        next_proposal_idx[m] += 1

        if w not in woman_partner:
            
            woman_partner[w] = m
        else:
            current_m = woman_partner[w]
            
            if women_rank[w][m] < women_rank[w][current_m]:
                
                woman_partner[w] = m
                free_men.append(current_m)
            else:
                
                free_men.append(m)

    return woman_partner

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 gale_shapley.py <input_file>")
        sys.exit(1)

    lines, n, men_order, women_order, men_prefs, women_prefs = parse_and_validate(sys.argv[1])

    
    for line in lines:
        print(line)
    print()

    
    woman_partner = gale_shapley(men_order, women_order, men_prefs, women_prefs)

    
    for w in women_order:
        print(f"{woman_partner[w]} {w}")

if __name__ == "__main__":
    main()