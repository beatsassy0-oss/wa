def decision(ip,score,atype):
    if score>=10:
        return "ban",','.join(atype) if atype else 'high score'
    elif score>=5:
        return "block", ','.join(atype) if atype else 'suspicious'
    else:
        return "allow",'ok'
