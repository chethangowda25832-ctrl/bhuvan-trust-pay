import urllib.request, json

base = 'http://127.0.0.1:5000/api'

def post(url, payload):
    data = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=data, headers={'Content-Type':'application/json'}, method='POST')
    try:
        resp = urllib.request.urlopen(req)
        return json.loads(resp.read()), resp.status
    except urllib.error.HTTPError as e:
        return json.loads(e.read()), e.code

def get(url):
    resp = urllib.request.urlopen(url)
    return json.loads(resp.read())

print("=== 1. LOGIN ===")
result, code = post(base+'/login', {'phone':'9876543210','pin':'1234'})
print(f"Status: {code} | Response: {result}")
if result.get('status') != 'ok':
    print("LOGIN FAILED - stopping")
    exit()

uid = result['user']['id']
balance = result['user']['balance']
pin_in_response = 'pin' in result['user']
print(f"User ID: {uid} | Balance: {balance} | PIN in response: {pin_in_response}")

print("\n=== 2. ANALYZE ===")
result, code = post(base+'/analyze', {'user_id':uid,'upi_id':'priya@trustpay','amount':100,'note':'test'})
print(f"Status: {code} | Risk: {result.get('risk_level')} | Score: {result.get('risk_score')}")

print("\n=== 3. SEND (correct PIN) ===")
result, code = post(base+'/send', {'sender_id':uid,'upi_id':'priya@trustpay','amount':100,'note':'test','risk_score':5,'pin':'1234'})
print(f"Status: {code} | Response: {result}")

print("\n=== 4. SEND (wrong PIN) ===")
result, code = post(base+'/send', {'sender_id':uid,'upi_id':'priya@trustpay','amount':100,'note':'test','risk_score':5,'pin':'9999'})
print(f"Status: {code} | Response: {result}")

print("\n=== 5. SEND (no PIN) ===")
result, code = post(base+'/send', {'sender_id':uid,'upi_id':'priya@trustpay','amount':100,'note':'test','risk_score':5})
print(f"Status: {code} | Response: {result}")
