import requests
import json

url = "https://api.github.com/users/ayaz-vahora1299"

print("Calling URL:", url)
try:
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print("\nName:", data["name"])
        print("\nPublic Repos:", data["public_repos"])
        print("\nBio:", data["bio"])
        print("\nEmail Id:",data["email"])
        print("\nHtml_Url :",data["html_url"])

        with open("API.json", "w") as f:
            json.dump(data, f, indent=2)
            print("Completed!")
    else:
        print("Error happened:", response.status_code)

except Exception as e:
    print("\nError:", e)