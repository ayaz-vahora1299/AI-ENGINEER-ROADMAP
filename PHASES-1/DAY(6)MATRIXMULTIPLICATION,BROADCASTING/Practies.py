import numpy as np

#[1]Matrix Multiplication
#matrix-1:(2,3)
words_matrix = np.array([
    [ 4 , 6 , 7],
    [ 6,  9,  1],
])

#matrix-2:(3,2)
weights = np.array([
    [ 3 , 1 ],
    [ 1 , 8 ],
    [ 7 , 1 ]
])

output = words_matrix @ weights
print(" Matrix Multiplication is :\n" ,output)
print("\n Matrix Shape :",output.shape)

#[2]BroadCasting

bias = np.array([10,5])
final_output = output + bias

print("\n After BroadCasting (+bias):\n",final_output)
print("\n Shape:",final_output.shape)