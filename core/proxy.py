import requests
def proxy(url,method,headers,data,cookies) :
    x = dict(headers)
    x.pop('Host', None)
    x.pop('Content-Length', None)
    x.pop('Transfer-Encoding', None)
    x.pop('Connection', None)
    return requests.request(url=url,method=method,headers=x, data=data,timeout=5,cookies=cookies)