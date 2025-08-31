#Perceptron Implementation for OR Logic Gate
import numpy as np
inp=np.array([
    [0,0],
    [0,1],
    [1,0],
    [1,1]
])
out=np.array([0,1,1,1])
weights=np.zeros(2)
bias=0
#Hyper parameters
learning_rate=0.3
epochs=7 
def activation_function(x):
    return 1 if x >= 0 else 0
for epoch in range(epochs):
    print(f"\nEpoch {epoch+1}")
    for x,y in zip(inp,out):
        linear_output = np.dot(weights, x) + bias
        prediction = activation_function(linear_output)
        error = y - prediction
        weights += learning_rate * error * x
        bias += learning_rate * error
        print(f"Input: {x}, Predicted: {prediction}, Actual: {y}, Weights: {weights}, Bias: {bias}")
    print("\nfinal weights:", weights)
    print("final bias:", bias)
#testing
for x in inp:
    linear_output=np.dot(weights,x)+bias
    prediction= activation_function(linear_output)
    print(f"Input:{x} -> prediction:{prediction}")
   



