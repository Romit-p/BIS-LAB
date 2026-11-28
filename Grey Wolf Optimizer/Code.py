import random
import itertools

locations = {
    'A': (0, 0),
    'B': (2, 5),
    'C': (5, 2),
    'D': (6, 6),
    'E': (8, 3)
}

def fitness(route):
    distance = 0

    for i in range(len(route) - 1):
        x1, y1 = locations[route[i]]
        x2, y2 = locations[route[i + 1]]

        distance += ((x2-x1)**2 + (y2-y1)**2)**0.5

    return distance

num_wolves = 8
num_iterations = 30

wolves = [
    random.sample(['B', 'C', 'D', 'E'], 4)
    for _ in range(num_wolves)
]

for iteration in range(num_iterations):

    wolves.sort(key=fitness)

    alpha = wolves[0][:]
    beta = wolves[1][:]
    delta = wolves[2][:]

    for wolf in wolves:

        candidates = [alpha, beta, delta]

        new_wolf = random.choice(candidates)[:]

        if random.random() < 0.5:
            i, j = random.sample(range(4), 2)
            new_wolf[i], new_wolf[j] = new_wolf[j], new_wolf[i]

        wolf[:] = new_wolf

wolves.sort(key=fitness)

best = wolves[0]

route = ['A'] + best + ['A']

print("Optimal Delivery Route:")
print(" -> ".join(route))
print("Minimum Distance:", round(fitness(best) +
    ((locations[best[-1]][0]-locations['A'][0])**2 +
     (locations[best[-1]][1]-locations['A'][1])**2)**0.5, 2))

