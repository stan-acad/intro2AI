from itertools import combinations

def get_frequent_itemsets(transactions, min_support):
    items = set(item for sublist in transactions for item in sublist)
    itemsets = [frozenset([item]) for item in items]
    
    # Simple pass to count support
    frequent_sets = []
    counts = {}
    for transaction in transactions:
        for itemset in itemsets:
            if itemset.issubset(transaction):
                counts[itemset] = counts.get(itemset, 0) + 1
    
    for itemset, count in counts.items():
        if count >= min_support:
            frequent_sets.append(itemset)
            
    return frequent_sets

data = [['milk', 'bread'], ['milk', 'diapers'], ['bread', 'apples'], ['milk', 'bread', 'diapers']]
print("EXAMPLE 1")
print("--- Frequent Grocery Items ---")
print("Frequent Items:", get_frequent_itemsets(data, 2))

from itertools import combinations

def find_frequent_itemsets(dataset, min_support):
    # 1. Count individual movie frequency
    movie_counts = {}
    for user_history in dataset:
        for movie in user_history:
            movie_counts[movie] = movie_counts.get(movie, 0) + 1
            
    # 2. Filter movies that meet min_support (L1)
    frequent_movies = {movie for movie, count in movie_counts.items() if count >= min_support}
    
    # 3. Generate Candidate Pairs (C2)
    candidate_pairs = list(combinations(sorted(frequent_movies), 2))
    
    # 4. Count support for pairs
    pair_counts = {}
    for pair in candidate_pairs:
        pair_set = set(pair)
        for user_history in dataset:
            if pair_set.issubset(user_history):
                pair_counts[pair] = pair_counts.get(pair, 0) + 1
                
    # 5. Filter frequent pairs (L2)
    frequent_pairs = {pair: count for pair, count in pair_counts.items() if count >= min_support}
    
    return frequent_movies, frequent_pairs

# Dataset: Users and their watch history
stream_data = [
    {'Inception', 'Interstellar', 'The Dark Knight'},
    {'Inception', 'Interstellar'},
    {'The Dark Knight', 'Avengers'},
    {'Inception', 'Interstellar', 'Toy Story'},
    {'Inception', 'The Dark Knight'},
    {'Inception', 'Interstellar'}
]

movies, pairs = find_frequent_itemsets(stream_data, 3)
print("\nEXAMPLE 2")
print("--- Frequent Movie Pairs ---")
for pair, count in pairs.items():
    print(f"{pair}: watched together {count} times")