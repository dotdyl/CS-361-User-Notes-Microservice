import requests, json

url = "http://127.0.0.1:6002/user_notes"

data = {
    "message" : "Watch out for spikes",
    "author" : "dotdyl",
    "additional_data" : {"x" : 15, "y" : 43}
}

response1 = requests.post(url, json=data)
print(json.dumps(response1.json(), indent = 4))

response2 = requests.get(url)
print(json.dumps(response2.json(), indent = 4))