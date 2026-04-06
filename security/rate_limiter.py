import time
requetes={}
seconds = 10
def rate_limit(ip,path,method):
    if path != "/login" or method!='POST':
        return 0
    now=time.time()
    if ip not in requetes:
        requetes[ip]=[]
    requetes[ip]=[t for t in requetes[ip]
                  if now-t <seconds]

    requetes[ip].append(now)
    counter=len(requetes[ip])

    if counter >= 15:
        return 10
    elif counter >= 5:
        return 5
    else :
        return 0


