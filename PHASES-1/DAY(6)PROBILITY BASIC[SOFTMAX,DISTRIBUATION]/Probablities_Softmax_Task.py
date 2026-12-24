import numpy as np
# I Love Eating hot ______

words=["pizza", "burger", "laptop", "shoes"]
logits = np.array([5.0, 3.5, -2.0, -3.0]) #raw scores

def Softmax(scores):
    exp_score = np.exp(scores)
    probablities = exp_score / np.sum(exp_score)
    return probablities

probs = Softmax(logits) 

for word , p in zip(words,probs):
    print(f"{word} : {round(p * 100,2 )} %")

print(f"Probabliries : {probs} = {np.sum(probs)}")

best_index = np.argmax(probs)
print("LLM PICKS NEXT WORD IS :",words[best_index])
