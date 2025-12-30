import random
import matplotlib.pyplot as plt

def monte_carlo_dice_simulation(num_throws=100000):
    counts = {i: 0 for i in range(2, 13)}
    for _ in range(num_throws):
        roll_sum = random.randint(1,6) + random.randint(1,6)
        counts[roll_sum] += 1

    probabilities = {k: v/num_throws for k, v in counts.items()}

    # Visualization
    plt.bar(probabilities.keys(), probabilities.values())
    plt.xlabel('Sum of dice')
    plt.ylabel('Probability')
    plt.title(f'Monte Carlo Dice Simulation ({num_throws} throws)')
    plt.show()

    return probabilities
