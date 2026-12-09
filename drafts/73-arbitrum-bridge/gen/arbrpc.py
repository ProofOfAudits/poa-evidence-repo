import json, urllib.request
B = hex(26392435)
URLS = ['https://eth.drpc.org', 'https://rpc.mevblocker.io']


def rpc(method, params, url=URLS[0]):
    r = urllib.request.Request(url, data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode(),
                               headers={'content-type': 'application/json', 'user-agent': 'curl/8'})
    return json.load(urllib.request.urlopen(r, timeout=60)).get('result')


def call(to, data, url=URLS[0]):
    return rpc('eth_call', [{"to": to, "data": data}, B], url)


def slot(a, s, url=URLS[0]):
    return rpc('eth_getStorageAt', [a, s, B], url)


def code(a, url=URLS[0]):
    return rpc('eth_getCode', [a, B], url)
