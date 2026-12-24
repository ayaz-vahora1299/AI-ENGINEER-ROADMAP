import numpy as np
import pandas as pd

#[1]Numpy
scores = np .array([0.85, 0.92, 0.40, 0.88])
avg_score =np.mean(scores)
max_score =np.max(scores)

print(f"Avgreage Scores is :{avg_score}")
print(f"Maximum Score is :{max_score}")

#[2]Pandas
raw_data={
    "question": ["What is AI?", "What is RAG?", None, "What is LLM?"],
    "answer": ["Artificial Intelligence", "Retrieval Augmented Generation", "Missing Q", "Large Language Model"],
    "quality_score": [0.95, 0.90, 0.50, 0.88]
}
print("Raw Data: \n",raw_data)
#Converting from Python dictionry to dataframe[tableform]
df = pd.DataFrame(raw_data)
print("Raw Table:\n ",df)

#remove missing value

clean_df = df.dropna()

#giving a specific Condition
top_df = clean_df[clean_df["quality_score"] > 0.90]
print("Cleanup_Data:\n",clean_df)
print(f"\n\nTop DataFrame:\n{top_df}")