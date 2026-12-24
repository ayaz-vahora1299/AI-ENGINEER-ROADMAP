import numpy as np
#embeddings : [power/beetry,food/fruit,finance]
Quary = np.array([0.9, 0.0, 0.1]) # fixed laptop battery
line_1 = np.array([0.85, 0.0, 0.15])#repair notebook power
line_2 = np.array([0.0, 0.95, 0.05])#ate a fresh    apple

def cosine_similarity(vect1,vect2):
    dot_product = np.dot(vect1,vect2)
    length_line_1 = np.linalg.norm(line_1)
    length_line_2 = np.linalg.norm(line_2)

    result = dot_product / length_line_1*length_line_2
    return result
sem_1 = cosine_similarity(Quary,line_1)
sem_2 = cosine_similarity(Quary,line_2)

print(f"\nLine 1  Similarity approx :{round(sem_1,3)}")
print(f"\nLine 2 Simmilarity approx :{round(sem_2,3)}")