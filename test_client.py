import requests, json

url = "http://127.0.0.1:6002/user_notes"

data = {
    "message" : "Watch out for spikes",
    "author" : "dotdyl",
    "level" : "tutorial",
    "additional_data" : {"x" : 15, "y" : 43}
}

response1 = requests.post(url, json=data)
print(json.dumps(response1.json(), indent = 4))

data = {
    "message" : "This guy got me lol",
    "author" : "dotdyl",
    "level" : "level_1",
    "additional_data" : {"x" : 15, "y" : 43}
}

response2 = requests.post(url, json=data)
print(json.dumps(response2.json(), indent = 4))

response3 = requests.get(url + "/all")
print(json.dumps(response3.json(), indent = 4))

data = {
    "level" : "tutorial"
}

response4 = requests.post(url + "/level", json=data)
print(json.dumps(response4.json(), indent = 4))