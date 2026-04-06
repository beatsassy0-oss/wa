import urllib.parse
def analyser(path,method,headers,body):
    if not body:
        decoded_body = ""
    else:
        if isinstance(body, bytes):
            decoded_body = urllib.parse.unquote_plus(body.decode("utf-8", errors="replace"))
        else:

            decoded_body = urllib.parse.unquote_plus(str(body))
    dic={
        "method":method,
        'url':path,
        "headers":dict(headers),
        "body":decoded_body
    }
    return dic