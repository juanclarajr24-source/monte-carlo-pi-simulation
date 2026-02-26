import random
import matplotlib.pyplot as plt

def visualize_pi(num_darts):
    # Data structures (lists) to store our coordinates!
    inside_x = []
    inside_y = []
    outside_x = []
    outside_y = []
    
    for _ in range(num_darts):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        
        # Linear Algebra logic: Checking distance from the origin
        if x**2 + y**2 <= 1:
            inside_x.append(x)
            inside_y.append(y)
        else:
            outside_x.append(x)
            outside_y.append(y)
            
    # Calculate Pi using the length of our 'inside' array
    pi_estimate = (4 * len(inside_x)) / num_darts
    print(f"Approximated Pi with {num_darts} darts: {pi_estimate}")
    
    # --- Visualization Magic ---
    plt.figure(figsize=(6, 6)) # Make the window a perfect square
    
    # Plot the dots on a coordinate plane
    plt.scatter(inside_x, inside_y, color='blue', s=1, label='Inside Circle')
    plt.scatter(outside_x, outside_y, color='red', s=1, label='Outside Circle')
    
    # Add labels and a title to the graph
    plt.title(f"Monte Carlo Pi Estimation: {pi_estimate:.4f}")
    plt.legend(loc="upper right")
    
    # Tell Python to open the window and show the graph!
    plt.show()

# Run the simulation with 10,000 darts
visualize_pi(10000)