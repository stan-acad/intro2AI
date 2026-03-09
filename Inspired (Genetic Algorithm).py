import random

# Configuration
POP_SIZE = 10
GENE_LENGTH = 20
MUTATION_RATE = 0.1
GENERATIONS = 50

def get_fitness(individual):
    """Fitness is simply the count of 1s."""
    return sum(individual)

def create_individual():
    return [random.randint(0, 1) for _ in range(GENE_LENGTH)]

def mutate(individual):
    for i in range(GENE_LENGTH):
        if random.random() < MUTATION_RATE:
            individual[i] = 1 - individual[i] # Flip bit

def crossover(parent1, parent2):
    point = random.randint(1, GENE_LENGTH - 1)
    return parent1[:point] + parent2[point:]

# 1. Initialize Population
population = [create_individual() for _ in range(POP_SIZE)]

for gen in range(GENERATIONS):
    # 2. Sort by fitness (Selection)
    population.sort(key=get_fitness, reverse=True)
    
    if get_fitness(population[0]) == GENE_LENGTH:
        print(f"Gen {gen}: Perfect individual found! {population[0]}")
        break

    # 3. Create next generation
    new_gen = population[:2] # Keep the top 2 (Elitism)
    
    while len(new_gen) < POP_SIZE:
        p1, p2 = random.sample(population[:5], 2) # Pick from top 5
        child = crossover(p1, p2)
        mutate(child)
        new_gen.append(child)
        
    population = new_gen
    print(f"Gen {gen}: Best Fitness = {get_fitness(population[0])}")