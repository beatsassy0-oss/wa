import re

def scorer(analyse):
    rules = [('sqli', r'["\']or1=1', 5)]
    sql_words1 = ['union', 'insert', 'update', 'delete', 'drop','where','information_schema']
    xss_words = ['<script','<iframe','<img','onload=','onclick=','<svg', '<math']
    score = 0
    atype = set()
    data=analyse.get('body','')+' '+analyse.get('path','')
    data=data.lower()
    for rule in rules:
        if re.search(rule[1],data):
            score+=rule[2]
            atype.add(rule[0])
    if 'or' in data or 'and' in data:
        score += 1
        atype.add('sqli')
    if 'select' in data and 'from' in data:
        score += 2
        atype.add('sqli')
    if 'sleep(' in data or 'benchmark(' in data:
        score += 4
        atype.add('sqli')
    if re.search(r'unionselect', data):
        score+=5
        atype.add('sqli')
    if 'javascript:' in data:
        score+=3
        atype.add('xss')
    if 'onerror=' in data:
        score+=3
        atype.add('xss')
    for word in sql_words1:
        if word in data:
            score+=1
            atype.add('sqli')
    for word in xss_words:
        if word in data:
            score+=1
            atype.add('xss')

    return score,atype