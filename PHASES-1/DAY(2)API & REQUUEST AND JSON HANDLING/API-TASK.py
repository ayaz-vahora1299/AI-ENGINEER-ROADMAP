import requests
import json

domain = "api" + "." + "adviceslip" + "." + "com"
url = "https://" + domain + "/advice"


print("Calling URL:",url)
try:
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print("Advice ID:",data["slip"]["id"])
        print("Advice",data["slip"]["advice"])

        with open("joke.json","w")as f:
            json.dump(data,f,indent=2)
    else:
        print("Error happend",response.status_code)
except Exception as e:
    print("Error",e)

