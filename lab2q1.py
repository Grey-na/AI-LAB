#Hebbian learning 
import numpy as np
inp =np.array ([
    [-1,-1,1],
    [-1,1,1],
    [1,-1,1],
    [1,1,1]
])
out= np.array([-1,-1,-1,1])
weights = np.zeros(3)
learning_rate = 1
for i in range(len(inp)):
    x=inp[i]
    y=out[i]
    weights+=learning_rate*x*y

print("Weights after Hebbian learning:", weights)

#teating the network
def predict(x):
    return 1 if np.dot(weights,x)>-1 else -1

print("Testing the network:")
for x in inp:
    print(f"Input:{x[1:]},output:{predict(x)}")



    