import numpy as np

anand = np.array([32,60,12])
Shimla =np.array([12,45,18])
Mumbai = np.array([30,85,20])

print(anand.shape)
Weather_Matrix =np.array([anand,Shimla,Mumbai])

print(Weather_Matrix)
print(Weather_Matrix.shape)
print(f"Difference: {anand-Shimla}") 