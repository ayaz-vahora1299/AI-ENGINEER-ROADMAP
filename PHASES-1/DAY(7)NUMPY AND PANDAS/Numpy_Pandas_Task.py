import numpy as np
import pandas as pd
dataset = {
    "prompt": ["Explain OOP", "Write SQL query", None, "Explain APIs"],
    "tokens":[50 , 25 , 5 , 60 ],
    "rating": [4.8, 3.5, 2.0, 4.9]
}
print("Raw data in python dictionary: \n",dataset)
df = pd.DataFrame(dataset)
print(f"Dataset in Table Formate: \n {df}")

clean_df = df.dropna()
print(f"Cleanup Dataset_Table:\n{clean_df}")

top_df = clean_df[clean_df["rating"] >= 4.5]
print(f"Top Rating Datset_table :\n{top_df}")

avg_df_token = clean_df["tokens"].to_numpy()

print(f"Avarage Token used in Prompt:\n{np.mean(avg_df_token)}")