#TEXT FILE HANDLING

with open("demo.txt","w")as f:
    f.write("\n[1]  DAY 1:function and oop concept complted/")
    f.write("\n*" * 5)

with open("demo.txt","a")as f:
    f.write("\n[2] DAY 1 :File handling and error handling started/")
    f.write("\n*" * 5)

with open("demo.txt","r")as f:
    print(f.read())

# JSON file Handling

import json

traker = {
    "intrn" : "AYAZ",
    "PHASE" : 1 ,
    "COMPLITED TOPIC" : ["FUNCTION","OOP","TEXT FILE HANDLING"]
}

with open("traker.json","w")as f:
    json.dump(traker,f,indent=2)

with open("traker.json","r")as f:
    my_data=json.load(f)
    print(my_data)

# ERROR HANDLING

try:
    with open("traker.json","r")as f:
        a=json.load(f)
        print("FILE FOUND :",a)
except FileNotFoundError:
    print("FILE WAS NOT FOUND")
except Exception as e :
    print("ANOTER ERROR : ",e)
finally :
    print("FILE CHECKED...........")
        
