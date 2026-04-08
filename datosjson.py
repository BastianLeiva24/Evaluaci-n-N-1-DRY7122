import json

with open("myfile.json") as json_file:
    ourjson = json.load(json_file)

token = ourjson["token"]
expires = ourjson["expires_in"]

print("Token:", token)
print("Tiempo restante:", expires)
