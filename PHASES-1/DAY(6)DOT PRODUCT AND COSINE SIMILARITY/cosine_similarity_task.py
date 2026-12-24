import numpy as np

user_query = np.array([0.8, 0.2, 0.0])# Python ai coding
note_1 = np.array([0.1, 0.9, 0.0])#cooking recipe
note_2 = np.array([0.75, 0.25, 0.0])#learn python for ML
note_3 = np.array([0.0, 0.1, 0.95])#Football Matches

def get_similarity(vec1,vec2):
    dot_product = np.dot(vec1,vec2)
    length_1=np.linalg.norm(vec1)
    length_2 = np.linalg.norm(vec2)
    result = dot_product/(length_1*length_2)
    return result
matche1= get_similarity(user_query,note_1)
matche2=get_similarity(user_query,note_2)
matche3=get_similarity(user_query,note_3)
print(f"Line-1 Similarity approx:{round(matche1,3)}")
print(f"Line-2 Similarity approx:{round(matche2,3)}")
print(f"Line-3 Similarity approx:{round(matche3,3)}")