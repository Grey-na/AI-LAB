#backpropagation algorithm
#multilayer perceptron learning
import numpy as np
def sigmoid_function(x):
  return 1/(1+np.exp(-x))
def sigmoid_derivative(x):
  return x*(1-x)
  #format: [weather,time,money,friends] #predicts whether you should go to movie or not
#input xor table
inputs=np.array([
   [0,0],
   [0,1],
   [1,0],
   [1,1]
])
labels=np.array([[0],[1],[1],[0]])
#seed for reproducibility
np.random.seed(1) #assigns same value

input_layer_neurons = inputs.shape[1] #4 inputs
hidden_layer_neurons = 3
output_neurons = 1
#random weights and biases
wh = np.random.uniform(size=(input_layer_neurons, hidden_layer_neurons)) #These are weights from input layer to hidden layer (2×2 matrix).
bh = np.random.uniform(size=(1, hidden_layer_neurons)) #These are biases for the hidden layer (1 bias per hidden neuron).
wo = np.random.uniform(size=(hidden_layer_neurons, output_neurons)) #These are weights from hidden layer to output (2 neurons → 1 neuron).
bo = np.random.uniform(size=(1, 1)) #Bias for the output neuron.
#training the neural network
epochs = 10000  #epoch vaneko number of times we want to train the network
learning_rate = 0.1
#forward propagation
for epoch in range(epochs):
  #forward pass
  hidden_input = np.dot(inputs, wh) + bh
  hidden_output = sigmoid_function(hidden_input)
  final_input = np.dot(hidden_output, wo) + bo
  final_output = sigmoid_function(final_input)

 #Backpropagation
  error = labels - final_output  #y-yk
  d_output = error * sigmoid_derivative(final_output) #yk(1-yk)

  error_hidden = d_output.dot(wo.T)
  d_hidden = error_hidden * sigmoid_derivative(hidden_output)

    # Update weights and biases
  wo += hidden_output.T.dot(d_output) * learning_rate
  bo += np.sum(d_output, axis=0, keepdims=True) * learning_rate
  wh += inputs.T.dot(d_hidden) * learning_rate
  bh += np.sum(d_hidden, axis=0, keepdims=True) * learning_rate

# Final prediction after training
print("Predicted Output:")
print(np.round(final_output, 3))

#test the network
def predict(features):
  hidden= sigmoid_function(np.dot(features,wh)+bh)
  output=sigmoid_function(np.dot(hidden,wo)+bo)
  return output

test_input=np.array([0,0])
decision=predict(test_input)
print("\nTest Decision (1=GO, 0= DONT GO):", decision)
print("decision:" "1" if decision>=0.5 else "0")