import numpy as np
#The Sky is _________.

words = ["Blue","cloudy","banana"]
logits = np.array([4.0, 2.0, -1.0]) #raw scroes

def softmax(scores):
    exp_score = np.exp(scores)
    probablity_score = exp_score / np.sum(exp_score)
    return probablity_score

probs = softmax(logits)

for word , p in zip(words,probs):
    print(f"{word} : {round(p*100,2)}%")

print(f"\nProbablities :{np.sum(probs)}")
print(f"{probs} = {np.sum(probs)}")


