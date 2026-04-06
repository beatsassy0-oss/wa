import hashlib
def fingerprint(request):
    data =f"{request.headers.get('User-Agent','')}|{request.headers.get('Accept','')}|{request.headers.get('Accept-Language','')}|{str(len(request.headers))}"
    return hashlib.md5(data.encode('utf-8')).hexdigest()