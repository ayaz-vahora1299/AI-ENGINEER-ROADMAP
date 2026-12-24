import json
try:
   
    with open("progress.json","r")as f:
        print(f"*****File was found:*****\n{json.load(f)}")
except FileNotFoundError:
    print("File Not Found ........")
    progress={
       "Name":"Ayaz",
       "Phases":1,
       "Topics" : ["Finction","OOP"]
    }
    with open("progress.json","w")as f:
        json.dump(progress,f,indent=2)

    if "FILE HANDLING"  not in progress["Topics"]:
        progress["Topics"].append("FILE HANDLING")
    
    with open("progress.json","w")as f:
        json.dump(progress,f,indent=2)
     
    

except Exception as e:
    print("Another Error:",e)
finally:
    print("FILE CHECKED COMPLETED........")