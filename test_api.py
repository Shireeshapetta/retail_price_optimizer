import requests

url = "http://127.0.0.1:5000/predict/"

data = {
    "cost": 500,
    "competitor_price": 700,
    "demand": 0.8,
    "season": 3,      # 0=Summer,1=Winter,2=Monsoon,3=Festive
    "festival": 1     # 0=No,1=Yes
}

response = requests.post(url, json=data)

print("Status:", response.status_code)
print("Output:", response.text)