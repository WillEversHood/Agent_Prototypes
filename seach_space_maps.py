import matplotlib.pyplot as plt
import numpy as np
import math
def shinka_powerlaw(x, y, a):
    # simulate power law data
    # aaume that lowest rated program is 0.2
    sim_data = np.linspace(0.2, 1 ,40)
    sim_data = sim_data ** (a)
    #print(1/y)
    score = (y ** (a)) / np.sum(sim_data)
    return score

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def shinka_weighted(x, y):
    """Another example function to generate a heatmap."""
    sim_data_rating = np.linspace(0.1,1,40)
    sim_data_offspring = np.linspace(0, 10, 40)
    # median fitness will be 0.5
    med_fit = 0.5
    gamma = 10
    pre_sig = (gamma * (y - med_fit))
    perf_score = sigmoid(pre_sig)
    novelty_score = 1 / (1 + x)
    omega = perf_score * novelty_score
    #print(omega)
    # calculate omega_sum
    pre_sig_omega = (gamma * (sim_data_rating - med_fit))
    perf_score_omega = 1 / (1 + np.exp(-pre_sig_omega))
    novelty_score_omega = 1 / (1 + sim_data_offspring)
    pre_omega_sum = perf_score_omega * novelty_score_omega
    omega_sum = np.sum(pre_omega_sum)
    probability = omega / omega_sum
    return probability

def BSF_(x, y):
    ''' simple best first search making the assumption that we are at the lowest node and the length parameter is 1'''
    return y
    


# Grid resolution
resolution = 1000  # Higher = more detailed

# Define bounds
x_min, x_max = 0, 10
y_min, y_max = 0.1, 1

# Create grid
x = np.linspace(x_min, x_max, resolution)
y = np.linspace(y_min, y_max, resolution)
X, Y = np.meshgrid(x, y)

# Compute Z values using your function
z1 = shinka_weighted(X, Y)
z2 = shinka_powerlaw(X, Y, 20)
z3 = BSF_(X, Y)  # Example usage
'''
fig, axs = plt.subplots(1, 3, figsize=(18, 6))

# Plot heatmaps
heatmaps = [z1, z2, z3]
titles = ['Weighted Performance/Novelty Selector', 'Power Function', 'Linear Performance']

for ax, Z, title in zip(axs, heatmaps, titles):
    im = ax.imshow(Z,extent=[0, 10, 0, 10], origin='lower', cmap='inferno')
    ax.set_title(title)
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_yticks([0, 10])           # Show only 0 and 1
    ax.set_yticklabels(['0', '1']) 
    plt.colorbar(im, ax=ax, shrink=0.7)

plt.tight_layout()
'''
plt.imshow(z1, extent=[0, 10, 0, 10], origin='lower', cmap='inferno')
plt.title('Weight Function Lambda = 20')
plt.xlabel('Children')
plt.ylabel('Solution Rating')
plt.yticks([0,10], [0, 1])

plt.show()