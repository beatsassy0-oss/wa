
from flask import Flask, redirect, url_for, request, Response, session
from core.proxy import proxy
from security.normalize import normalizer
from utils.logger import logger
from core.analyser import analyser
from core.scorer import scorer
from database.init_db import init_db
from database.db import logs_attack, banned_ip, is_banned, score_fingerprint, update_fingerprint, alogs
from security.rate_limiter import rate_limit
from security.fingerprint import fingerprint
from core.decision import decision


app = Flask(__name__)
app.secret_key='wafisoursolution'
@app.route('/',methods=['GET','POST'],defaults={'d':''})
@app.route('/<path:d>',methods=['GET','POST'])
def catch_all(d):
    if d=='logout':
        session.clear()
        return redirect('/')
    ipp=request.remote_addr
    fpp=fingerprint(request)
    b = '/' if d == '' else '/' + d
    if is_banned(ip=ipp):
        return 'you are banned', 403
    logger(methode=request.method,path=b)
    analyse = analyser(path=b,method=request.method, headers=request.headers, body=request.get_data())
    analyse=normalizer(analyse)
    py=analyse.get('body','')+'|'+analyse.get('path','')
    print("DATA =>", analyse)
    score,atype = scorer(analyse)
    print(score)
    score += score_fingerprint(fp=fpp)
    print(score)
    update_fingerprint(fp=fpp, ip=ipp)
    score +=rate_limit(ip=ipp,path=b,method=request.method)
    print(score)
    dec, comment = decision(ip=ipp, score=score, atype=atype)
    alogs(ip=ipp,path=b,payload=py,score=score,method=request.method)
    if dec=='ban':
        logs_attack(ip=ipp,path=b,payload=py,attack_type=comment,score=score)
        banned_ip(ip=ipp,reason=comment)
        return "Blocked by WAF,YOU ARE BANNED", 403
    elif dec=='block':
        logs_attack(ip=ipp, path=b, payload=py, attack_type=comment,score=score)
        return "Blocked by WAF", 403
    p='http://127.0.0.1:5001/'+d
    x=dict(request.headers)
    resp = proxy(url=p,method=request.method,headers=x,data=request.get_data(),cookies=request.cookies)
    response = Response(resp.content, status=resp.status_code)
    set_cookie_values = resp.raw.headers.get_all('Set-Cookie') if hasattr(resp.raw.headers,'get_all') else resp.headers.get('Set-Cookie')
    if set_cookie_values:

        if isinstance(set_cookie_values, list):
            for cookie in set_cookie_values:
                response.headers.add('Set-Cookie', cookie)
        else:
            response.headers.add('Set-Cookie', set_cookie_values)

    return response


if __name__ == '__main__':
    init_db()
    app.run(debug=True,port=5000)

