import numpy as np

# Define training data (bipolar inputs and bias)
inputs = np.array([
    [-1, -1, 1],
    [-1,  1, 1],
    [ 1, -1, 1],
    [ 1,  1, 1]
])

# Bipolar targets for OR gate
targets = np.array([-1, 1, 1, 1])

# Initialize weights and bias
weights = np.zeros(3)

learning_rate = 1

# Hebbian learning rule
for i in range(len(inputs)):
    x = inputs[i]
    t = targets[i]
    weights += learning_rate * x * t  # Hebbian rule

print(f"Trained weights = {weights}")

# Test the learned model
def predict(x):
    return 1 if np.dot(weights, x) > -1 else -1

print("\nTesting:")
for x in inputs:
    print(f"Input: {x}, Predicted Output: {predict(x)}")


