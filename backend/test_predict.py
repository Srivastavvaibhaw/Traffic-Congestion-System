import urllib.request
import urllib.error
import json

data = json.dumps({'time_of_day': 15, 'day_of_week': 3, 'weather': 0, 'road_type': 1}).encode('utf-8')
req = urllib.request.Request('http://localhost:5000/api/predict', data=data, headers={'Content-Type': 'application/json'})
try:
    with urllib.request.urlopen(req) as response:
        print(response.read().decode('utf-8'))
except urllib.error.HTTPError as e:
    print(e.read().decode('utf-8'))
