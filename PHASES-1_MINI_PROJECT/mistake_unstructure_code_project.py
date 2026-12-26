import requests
import json 
import numpy as np
import asyncio


domain = "api" + "." + "adviceslip" + "." + "com"
url = "https://" + domain + "/advice"
print("Calling URL:",url)
class StudyAssistant:
   
    def __init__(self):
            
        try:
            response = requests.get(url)

            if response.status_code == 200:
                data = response.json()
                print("Today's Study_tip:",data["slip"]["advice"])

                with open("study_tip.json","w")as f:
                    json.dump("["+data +"],\n",f,indent=2)
            else:
                print("Error happend",response.status_code)
        except Exception as e:
            print("Internet ConnetionvFailed :\n",)
            with open("study_tip.json","r")as f:
                print("Bakup_study_Tip :\n ",f.read())



        self.word_1 = ["python","oop","APIs"]
        self.word_2 = ["Vectors","Cosine","softmax"]
        self.word_3 = ["Git","Command","Line"]
        self.note_1 = np.array([0.9, 0.1, 0.0]) # "Python OOP & APIs"
        self.note_2 = np.array([0.1, 0.9, 0.0]) # "Vectors & Cosine Similarity"
        self.note_3 = np.array([0.0, 0.1, 0.9]) # "Git & Command Line"

        #change in argmax()
        self.user_quary = np.array([float(input("Enter The Score:\n")) for i in range(0,3)])
        
        print("*****Best Index is: ",np.argmax(self.user_quary))
    
        def cosine_simalarity(quarys,notes): 
            DotProduct=np.dot(quarys,notes)
            len_1 = np.linalg.norm(quarys)
            len_2 = np.linalg.norm(notes)
            result_cosine = DotProduct / (len_1 * len_2)
            return result_cosine
        self.match_1 = cosine_simalarity(self.user_quary,self.note_1)
        self.match_2=cosine_simalarity(self.user_quary,self.note_2)
        self.match_3=cosine_simalarity(self.user_quary,self.note_3)
        print(f"Note_1_match :{round(self.match_1,2)}%")
        print(f"Note_2_match :{round(self.match_2,2)}%")
        print(f"Note_3_match :{round(self.match_3,2)}%")

        

        def softmax(scores):
              exp_scores= np.exp(scores)
              result1 = exp_scores / np.sum(exp_scores)
              return result1

        scores = np.array([self.match_1,self.match_2,self.match_3])
        best_index =np.argmax(scores)
        
        if self.match_1 > self.match_2 and self.match_1 > self.match_3:
            probabilites = softmax(self.note_1)
        elif  self.match_1 < self.match_2 and self.match_2 > self.match_3:
            probabilites = softmax(self.note_2)
        elif  self.match_3 > self.match_1 and self.match_2 < self.match_3:
            probabilites = softmax(self.note_3)

        if self.match_1 > self.match_2 and self.match_1 >self. match_3:
            for w1 , p in zip(self.word_1,probabilites):
                print(f"{w1} : {round(p*100,2)}%")
        elif self.match_1 <self. match_2 and self.match_2 > self.match_3:
            for w2 , p in zip(self.word_2,probabilites):
                print(f"{w2} : {round(p*100,2)}%")
        elif self.match_3 > self.match_1 and self.match_2 < self.match_3:
            for w3 , p in zip(self.word_3,probabilites):
                print(f"{w3} : {round(p*100,2)}%")

        
        
    
        
        if self.match_1 > self.match_2 and self.match_1 > self.match_3:
                self.select_word = self.word_1
        elif self.match_1 < self.match_2 and self.match_2 > self.match_3:
                self.select_word = self.word_2
        elif self.match_3 > self.match_1 and self.match_2 < self.match_3:
                self.select_word = self.word_3 
async def print_words(words):
    for w in words:
        print(w,end=" ", flush=True)
        await asyncio.sleep(0.2)  
    print()

    
        
async def main():
      study = StudyAssistant()
      await print_words(study.select_word)
      with open("Top note_word.txt","a")as f:
               f.write(" ".join(study.select_word)+"\n")
               
asyncio.run(main())
      

