#Perceptron implementation for AND gate
import numpy as np
#AND gates inputs
inp=np.array([
    [0,0],
    [0,1],
    [1,0],
    [1,1]
])
#corresponding AND gates output
out=np.array([0,0,0,1])
#initialize weightd and bias
weights=np.zeros(2)
bias=0
#Hyper parameter
learning_rate=0.7
epochs=5
#Activation function
def activation_function(x):
    return 1 if x >= 0 else 0
#Training the perceptron
for epochs in range(epochs):
    print(f"\nEpoch {epochs+1}")
    for x,y in zip(inp,out):
        linear_output = np.dot(weights, x) + bias
        prediction = activation_function(linear_output)
        error = y - prediction
        #updates weight and bias
        weights += learning_rate * error * x
        bias += learning_rate * error
        print(f"Input: {x}, Predicted: {prediction}, Actual: {y}, Weights: {weights}, Bias: {bias}")
    #final model output
    print("\nfinal weights:", weights)
    print("final bias:", bias)
#testing
for x in inp:
    linear_output=np.dot(weights,x)+bias
    prediction= activation_function(linear_output)
    print(f"Input:{x} -> prediction:{prediction}")
   



