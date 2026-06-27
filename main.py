import json, unittest, datetime

with open("./data-1.json","r") as f:
    jsonData1 = json.load(f)
with open("./data-2.json","r") as f:
    jsonData2 = json.load(f)
with open("./data-result.json","r") as f:
    jsonExpectedResult = json.load(f)

def convertFromFormat1(jsonObject):
    parts = jsonObject["location"].split("/")
    return {
        'deviceID': jsonObject['deviceID'],
        'deviceType': jsonObject['deviceType'],
        'timestamp': jsonObject['timestamp'],
        'location': {
            'country': parts[0],
            'city': parts[1],
            'area': parts[2],
            'factory': parts[3],
            'section': parts[4]
        },
        'data': {
            'status': jsonObject['operationStatus'],
            'temperature': jsonObject['temp']
        }
    }

def convertFromFormat2(jsonObject):
    dt = datetime.datetime.fromisoformat(jsonObject['timestamp'].replace('Z', '+00:00'))
    ms = int(dt.timestamp() * 1000)
    return {
        'deviceID': jsonObject['device']['id'],
        'deviceType': jsonObject['device']['type'],
        'timestamp': ms,
        'location': {
            'country': jsonObject['country'],
            'city': jsonObject['city'],
            'area': jsonObject['area'],
            'factory': jsonObject['factory'],
            'section': jsonObject['section']
        },
        'data': {
            'status': jsonObject['data']['status'],
            'temperature': jsonObject['data']['temperature']
        }
    }


class TestSolution(unittest.TestCase):

    def test_convertFromFormat1(self):
        self.assertEqual(convertFromFormat1(jsonData1), jsonExpectedResult)

    def test_convertFromFormat2(self):
        self.assertEqual(convertFromFormat2(jsonData2), jsonExpectedResult)

if __name__ == '__main__':
    unittest.main()
