import random

def get_fitness(color, target):
    # Euclidean distance between two colors (lower distance = higher fitness)
    r_diff = (color[0] - target[0]) ** 2
    g_diff = (color[1] - target[1]) ** 2
    b_diff = (color[2] - target[2]) ** 2
    return 1 / (1 + (r_diff + g_diff + b_diff)**0.5)

def evolve_color(target_rgb, pop_size=20, generations=100):
    # 1. Initial Population: Random RGB values (0-255)
    population = [(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)) 
                  for _ in range(pop_size)]

    for gen in range(generations):
        # Sort by fitness (Best color first)
        population = sorted(population, key=lambda c: get_fitness(c, target_rgb), reverse=True)
        
        best_color = population[0]
        if best_color == target_rgb:
            break

        # 2. Selection & Crossover (Single-point crossover)
        # We take the top two colors and mix their RGB components
        p1, p2 = population[0], population[1]
        child = (p1[0], p2[1], p1[2]) # Inherits Red/Blue from P1, Green from P2

        # 3. Mutation (Slightly nudge one color channel)
        if random.random() < 0.2:
            channel = random.randint(0, 2)
            mutation_amount = random.choice([-10, 10])
            new_val = max(0, min(255, child[channel] + mutation_amount))
            
            # Reconstruct child with mutated channel
            temp_list = list(child)
            temp_list[channel] = new_val
            child = tuple(temp_list)

        # Replace the worst individual with the new child
        population[-1] = child

    return population[0], gen

# Target: A specific Royal Purple
target = (128, 0, 128)
best, generation = evolve_color(target)

print('EXAMPLE 1')
print(f"Target Color: {target}")
print(f"Evolved Color: {best}")
print(f"Converged in generation: {generation}")