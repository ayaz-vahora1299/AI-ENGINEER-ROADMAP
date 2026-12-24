import numpy as np
#[1&2] Matrix Multiplication with broadcasting via Bias
#matrix-1 :(3,2)
input_x = np.array([
    [6 , 8],
    [4 , 3],
    [8 , 5]
])

#matrix -2 =(2,4)
weights = np.array([
    [5 , 4 , 3  , 9],
    [2 , 8 , 5 , 2],

])

#bias : (4,) 

bias = np.array([10,20,30,40])

Final_output = (input_x @ weights) + bias

print("\n The Final_Output is :\n",Final_output)
print("\nShape : ",Final_output.shape)