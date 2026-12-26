import asyncio
import json
import os
import numpy as np
import requests


class StudyAssistant:
  

  def __init__(self):
    domain = "api" + "." + "adviceslip" + "." + "com"
    self.url = "https://" + domain + "/advice"
    self.log_file = "study_log.json"

   
    self.titles = [
        "Python OOP & APIs",
        "Vectors & Cosine Similarity",
        "Git & Command Line",
    ]
    self.notes = [
        np.array([0.9, 0.1, 0.0]),
        np.array([0.1, 0.9, 0.0]),
        np.array([0.0, 0.1, 0.9]),
    ]

  
  def fetch_advice(self):
    try:
      response = requests.get(self.url, timeout=5)
      if response.status_code == 200:
        data = response.json()
        advice = data["slip"]["advice"]
        print("\nToday's Study Tip:", advice)
        return advice
    except requests.exceptions.RequestException:
      # Internet off hone par app crash nahi hoga, backup tip dega
      backup = "Keep coding every day! Small steps lead to big results."
      print("\n[Offline Mode] Backup Study Tip:", backup)
      return backup

  
  def cosine_similarity(self, query, note):
    dot_product = np.dot(query, note)
    norm_1 = np.linalg.norm(query)
    norm_2 = np.linalg.norm(note)
    return dot_product / (norm_1 * norm_2)

  def softmax(self, scores):
    exp_scores = np.exp(scores)
    return exp_scores / np.sum(exp_scores)

  def find_best_note(self, user_query):
    
    scores = [self.cosine_similarity(user_query, note) for note in self.notes]
    scores = np.array(scores)

    
    probabilities = self.softmax(scores)

   
    print("\n--- Topic Confidence Scores ---")
    for title, prob in zip(self.titles, probabilities):
      print(f"{title}: {round(prob * 100, 2)}%")

    best_index = np.argmax(scores)
    best_title = self.titles[best_index]
    best_confidence = round(float(probabilities[best_index] * 100), 2)
    return best_title, best_confidence

  
  async def stream_output(self, text):
    print("\nBest Matched Note: ", end="")
    for word in text.split():
      print(word, end=" ", flush=True)
      await asyncio.sleep(0.2)
    print("\n")

  
  def save_history(self, advice, matched_topic, confidence):
    new_entry = {
        "advice": advice,
        "matched_topic": matched_topic,
        "confidence_percent": confidence ,
    }

    
    if os.path.exists(self.log_file):
      with open(self.log_file, "r") as f:
        history = json.load(f)
    else:
      history = []

    history.append(new_entry)

    with open(self.log_file, "w") as f:
      json.dump(history, f, indent=2)
    print(f"Saved run log to {self.log_file}!")



async def main():
  assistant = StudyAssistant()

  
  advice = assistant.fetch_advice()

  
  print("\nEnter 3 interest scores (e.g., 0.85, 0.15, 0.0):")
  user_query = np.array(
      [float(input(f"Score {i+1}: ")) for i in range(3)]
  )

  
  best_topic, confidence = assistant.find_best_note(user_query)

  
  await assistant.stream_output(best_topic)

  
  assistant.save_history(advice, best_topic, confidence)


if __name__ == "__main__":
  asyncio.run(main())
